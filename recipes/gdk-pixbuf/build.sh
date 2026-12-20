#!/bin/bash

set -xeo pipefail

meson_config_args=(
    --backend=ninja
    -Ddocumentation=false
    -Dman=false
    -Dglycin=disabled
    -Dgio_sniffing=false
    -Dinstalled_tests=false
    -Drelocatable=true
    -Dgtk_doc=false
    -Dman=false
    -Dothers=enabled
)

if [[ "$target_platform" = osx-* ]] ; then
    # The -dead_strip_dylibs option breaks g-ir-scanner in this package: the
    # scanner links a test executable to find paths to dylibs, but with this
    # option the linker strips them out. The resulting error message is
    # "ERROR: can't resolve libraries to shared libraries: ...".
    export LDFLAGS="$(echo $LDFLAGS |sed -e "s/-Wl,-dead_strip_dylibs//g")"
    export LDFLAGS_LD="$(echo $LDFLAGS_LD |sed -e "s/-dead_strip_dylibs//g")"
fi

# get meson to find pkg-config when cross compiling
export PKG_CONFIG=$BUILD_PREFIX/bin/pkg-config

# need to find gobject-introspection-1.0 as a "native" (build) pkg-config dep
# meson uses PKG_CONFIG_PATH to search when not cross-compiling and
# PKG_CONFIG_PATH_FOR_BUILD when cross-compiling,
# so add the build prefix pkgconfig path to the appropriate variables
export PKG_CONFIG_PATH_FOR_BUILD=$BUILD_PREFIX/lib/pkgconfig
export PKG_CONFIG_PATH=$PKG_CONFIG_PATH:$BUILD_PREFIX/lib/pkgconfig

export XDG_DATA_DIRS=${XDG_DATA_DIRS}:$PREFIX/share

# ensure that the post install script is ignored
export DESTDIR="/"

if [[ "$CONDA_BUILD_CROSS_COMPILATION" == "1" ]]; then
  unset _CONDA_PYTHON_SYSCONFIGDATA_NAME
  (
    mkdir -p native-build

    export CC=$CC_FOR_BUILD
    export AR="$($CC_FOR_BUILD -print-prog-name=ar)"
    export NM="$($CC_FOR_BUILD -print-prog-name=nm)"
    export LDFLAGS=${LDFLAGS//$PREFIX/$BUILD_PREFIX}
    export PKG_CONFIG_PATH=${BUILD_PREFIX}/lib/pkgconfig

    # Keep CPPFLAGS for system include settings
    export CPPFLAGS=${CPPFLAGS//$PREFIX/$BUILD_PREFIX}
    unset CFLAGS

    export host_alias=$build_alias

    meson setup native-build \
        "${meson_config_args[@]}" \
        --buildtype=release \
        --prefix=$BUILD_PREFIX \
        -Dintrospection=enabled \
        -Dlibdir=lib \
        --wrap-mode=nofallback

    # This script would generate the functions.txt and dump.xml and save them
    # This is loaded in the native build. We assume that the functions exported
    # by glib are the same for the native and cross builds
    export GI_CROSS_LAUNCHER=$BUILD_PREFIX/libexec/gi-cross-launcher-save.sh
    ninja -v -C native-build -j ${CPU_COUNT}
    ninja -C native-build install -j ${CPU_COUNT}

    # Store generated introspection information
    mkdir -p introspection/gir introspection/typelib
    cp -vap $BUILD_PREFIX/lib/girepository-1.0/GdkPix*.typelib introspection/typelib/
    cp -vap $BUILD_PREFIX/share/gir-1.0/GdkPix*.gir introspection/gir/
  )
  export GI_CROSS_LAUNCHER=$BUILD_PREFIX/libexec/gi-cross-launcher-load.sh
  meson_config_args+=(-Dintrospection=disabled)
else
  meson_config_args+=(-Dintrospection=enabled)
fi

meson setup builddir \
    ${MESON_ARGS} \
    "${meson_config_args[@]}" \
    --prefix=$PREFIX \
    -Dlibdir=lib \
    --wrap-mode=nofallback
ninja -v -C builddir -j ${CPU_COUNT}
ninja -C builddir install -j ${CPU_COUNT}

if [[ "$CONDA_BUILD_CROSS_COMPILATION" == "1" ]]; then
  # Install GIR/typelib files from the native build
  mkdir -p $PREFIX/lib/girepository-1.0 $PREFIX/share/gir-1.0
  cp -vap introspection/typelib/* $PREFIX/lib/girepository-1.0/
  cp -vap introspection/gir/* $PREFIX/share/gir-1.0/
fi

# Since we're based on rattler-build, we need to manually install the post-link
# script.

cp $RECIPE_DIR/post-link.sh $PREFIX/bin/.gdk-pixbuf-post-link.sh
chmod +x $PREFIX/bin/.gdk-pixbuf-post-link.sh

--liquibase formatted sql
--changeset python-agent-platform:25
--comment sqlmigrate warden_fabric.0005_fleetrepo_active — Story 35.2 (EGM S54): a repo a complete listing no longer names goes inactive.

--
-- Add field active to fleetrepo
--
ALTER TABLE "warden_fabric_fleetrepo" ADD COLUMN "active" boolean DEFAULT true NOT NULL;
ALTER TABLE "warden_fabric_fleetrepo" ALTER COLUMN "active" DROP DEFAULT;
--rollback ALTER TABLE "warden_fabric_fleetrepo" DROP COLUMN IF EXISTS "active";

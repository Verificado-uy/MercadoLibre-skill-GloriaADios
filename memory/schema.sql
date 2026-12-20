-- PostgreSQL starter schema. Review, adapt and migrate before production.
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE tenants (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE seller_accounts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_id TEXT NOT NULL,
  site_id TEXT NOT NULL,
  currency CHAR(3),
  timezone TEXT,
  display_name TEXT,
  connection_status TEXT NOT NULL DEFAULT 'pending',
  operation_mode TEXT NOT NULL DEFAULT 'READ_ONLY'
    CHECK (operation_mode IN ('READ_ONLY','RECOMMEND','AUTHORIZED_EXECUTION')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, seller_id, site_id)
);

CREATE TABLE sync_checkpoints (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  resource_name TEXT NOT NULL,
  cursor_value TEXT,
  last_source_updated_at TIMESTAMPTZ,
  last_synced_at TIMESTAMPTZ,
  status TEXT NOT NULL DEFAULT 'never_synced',
  error_summary TEXT,
  UNIQUE (seller_account_id, resource_name)
);

CREATE TABLE data_snapshots (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  resource_type TEXT NOT NULL,
  resource_id TEXT NOT NULL,
  period_start TIMESTAMPTZ,
  period_end TIMESTAMPTZ,
  observed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  source_updated_at TIMESTAMPTZ,
  synced_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  source_name TEXT NOT NULL,
  payload JSONB NOT NULL,
  payload_sha256 TEXT NOT NULL,
  quality_status TEXT NOT NULL DEFAULT 'observed',
  UNIQUE (seller_account_id, resource_type, resource_id, observed_at)
);
CREATE INDEX idx_snapshots_resource_period ON data_snapshots
  (seller_account_id, resource_type, period_start, period_end);

CREATE TABLE goals (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  metric_key TEXT NOT NULL,
  baseline NUMERIC,
  target NUMERIC NOT NULL,
  actual NUMERIC,
  unit TEXT,
  valid_from DATE NOT NULL,
  valid_until DATE,
  status TEXT NOT NULL DEFAULT 'active',
  rationale TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE analysis_runs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  analysis_type TEXT NOT NULL,
  period_start TIMESTAMPTZ,
  period_end TIMESTAMPTZ,
  formula_version TEXT NOT NULL,
  input_fingerprint TEXT NOT NULL,
  source_freshness JSONB NOT NULL DEFAULT '{}'::jsonb,
  result JSONB NOT NULL,
  limitations JSONB NOT NULL DEFAULT '[]'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_analysis_latest ON analysis_runs (seller_account_id, analysis_type, created_at DESC);

CREATE TABLE experiments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  hypothesis TEXT NOT NULL,
  entity_type TEXT,
  entity_id TEXT,
  baseline JSONB NOT NULL DEFAULT '{}'::jsonb,
  change_proposed JSONB NOT NULL,
  authorization JSONB,
  started_at TIMESTAMPTZ,
  ended_at TIMESTAMPTZ,
  outcome JSONB,
  conclusion TEXT,
  confidence TEXT,
  status TEXT NOT NULL DEFAULT 'planned',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE action_audit (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  actor_type TEXT NOT NULL,
  actor_id TEXT,
  action_type TEXT NOT NULL,
  resource_type TEXT NOT NULL,
  resource_id TEXT,
  idempotency_key TEXT,
  before_state JSONB,
  requested_change JSONB NOT NULL,
  authorization JSONB,
  api_request_id TEXT,
  api_result JSONB,
  verification_status TEXT NOT NULL DEFAULT 'PENDING'
    CHECK (verification_status IN ('PENDING','VERIFIED','FAILED','UNKNOWN')),
  verified_state JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  verified_at TIMESTAMPTZ,
  UNIQUE (seller_account_id, idempotency_key)
);

CREATE TABLE webhook_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  event_key TEXT NOT NULL,
  topic TEXT NOT NULL,
  resource_uri TEXT,
  received_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  processed_at TIMESTAMPTZ,
  status TEXT NOT NULL DEFAULT 'RECEIVED',
  retry_count INTEGER NOT NULL DEFAULT 0,
  payload JSONB NOT NULL,
  error_summary TEXT,
  UNIQUE (seller_account_id, event_key)
);

CREATE TABLE alerts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
  seller_account_id UUID NOT NULL REFERENCES seller_accounts(id) ON DELETE CASCADE,
  severity TEXT NOT NULL,
  alert_type TEXT NOT NULL,
  title TEXT NOT NULL,
  details JSONB NOT NULL DEFAULT '{}'::jsonb,
  status TEXT NOT NULL DEFAULT 'OPEN',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  resolved_at TIMESTAMPTZ
);

-- Production requirements not fully expressed in this starter schema:
-- 1. Enforce tenant isolation with Row Level Security and application authorization.
-- 2. Store OAuth credentials only in an encrypted secrets table/service, not in snapshots.
-- 3. Consider partitioning snapshots/events by date at scale.
-- 4. Apply migrations, backups, restore tests, retention and data-subject workflows.

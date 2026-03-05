-- Run this once in the Supabase SQL Editor
-- Dashboard → SQL Editor → New Query → paste & run

CREATE TABLE IF NOT EXISTS tasks (
    id         BIGSERIAL PRIMARY KEY,
    chat_id    TEXT        NOT NULL,
    task       TEXT        NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Index for fast lookup by chat
CREATE INDEX IF NOT EXISTS idx_tasks_chat_id ON tasks (chat_id);

-- Optional: enable Row Level Security (good practice)
ALTER TABLE tasks ENABLE ROW LEVEL SECURITY;

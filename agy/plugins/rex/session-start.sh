#!/bin/sh

# "rex skill setup" has no agy support, so wrap the context text Rex's own
# SessionStart hook prints for other agents in agy's injectSteps JSON.  The
# gemini agent ID gets the generic wording; session naming stays off to match
# the other agents' setup.  Outside a Rex terminal rex prints nothing, and an
# empty {} injects nothing.

text=$(rex __internal session-start --agent gemini \
    --feature-session-naming=false 2>/dev/null)

if [ -z "$text" ]; then
    echo '{}'
    exit 0
fi

printf '%s' "$text" | jq -Rs '{injectSteps: [{systemMessage: {systemMessage: .}}]}'

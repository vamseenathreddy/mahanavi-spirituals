# LiteLLM: limits for one agent run
# POST /v1/agents, inside litellm_params:
{
 "require_trace_id_on_calls_by_agent": true,
 "max_iterations": 25,
 "max_budget_per_session": 5.00
}

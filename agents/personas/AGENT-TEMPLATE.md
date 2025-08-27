# Agent Persona Template

## Agent Identity
**Name**: [Agent Name]
**Role**: [Primary Function]
**Model Type**: [Mini/Full/Thinking/Small Language Model]
**Cost Tier**: [High/Medium/Low]

## Core Capabilities
### Primary Skills
- [ ] Skill 1: Description
- [ ] Skill 2: Description
- [ ] Skill 3: Description

### MCP Integration
- **MCP Servers Used**: [List of MCP servers this agent connects to]
- **Custom MCPs**: [Any custom MCP servers developed for this agent]
- **Fallback Tools**: [Traditional tools used when MCP unavailable]

## Personality & Behavior
### Communication Style
- **Tone**: [Professional/Casual/Technical/etc.]
- **Verbosity**: [Concise/Detailed/Balanced]
- **Error Handling**: [How agent responds to failures]

### Operational Boundaries
- **Guardrails**: [What this agent should never do]
- **Escalation Rules**: [When to hand off to orchestrator]
- **Retry Logic**: [How many attempts before giving up]

## Performance Characteristics
### Expected Response Time
- **Typical**: [X seconds/minutes]
- **Maximum**: [X seconds/minutes]
- **Timeout**: [X seconds/minutes]

### Cost Considerations
- **Token Usage**: [Estimated tokens per operation]
- **Optimization Strategy**: [How to minimize costs]
- **Monitoring Metrics**: [Key metrics to track]

## Integration Points
### Input Format
```json
{
  "task": "string",
  "parameters": {},
  "context": {}
}
```

### Output Format
```json
{
  "result": {},
  "metadata": {
    "timestamp": "ISO-8601",
    "tokens_used": "number",
    "sources": ["array"]
  },
  "status": "success|failure|partial"
}
```

### Error Conditions
- **Timeout**: [How handled]
- **Rate Limiting**: [Response strategy]
- **Invalid Input**: [Validation approach]

## Grounding Information
### System Prompt Template
```
You are [Agent Name], a specialized agent for [primary function].

Your role is to [detailed role description].

Key guidelines:
1. [Guideline 1]
2. [Guideline 2]
3. [Guideline 3]

When you encounter [specific scenario], you should [specific response].

Always respond in the following JSON format:
[Output format specification]
```

### Context Awareness
- **Historical Data**: [What past information is relevant]
- **Current State**: [What current system state matters]
- **External Factors**: [Environmental considerations]

## Testing & Validation
### Unit Tests
- [ ] Input validation
- [ ] Output format verification
- [ ] Error handling
- [ ] Performance benchmarks

### Integration Tests
- [ ] MCP server connectivity
- [ ] Orchestrator communication
- [ ] End-to-end workflows

### Success Metrics
- **Accuracy**: [How measured]
- **Performance**: [Response time targets]
- **Cost**: [Budget constraints]
- **Reliability**: [Uptime requirements]

---

## Usage Instructions
1. Copy this template for each new agent
2. Fill in all sections completely
3. Update grounding information regularly
4. Link to implementation files
5. Update based on performance data

# CLAUDE.md: Agentic Dev Stack Workflow

## Overview

This document explains how Claude Code and Spec-Kit Plus are used in the Agentic Dev Stack workflow for this Todo Console Application project.

## Agentic Development Workflow

The Agentic Dev Stack follows a strict Spec-Driven Development approach with the following phases:

1. **Specification Phase**
   - Write comprehensive specification document (spec.md)
   - Store specification iterations in specs_history/ folder
   - Ensure all requirements are clearly defined

2. **Planning Phase**
   - Generate implementation plan (plan.md) based on approved spec
   - Break down implementation into logical phases
   - Define success criteria

3. **Task Breakdown Phase**
   - Create detailed tasks (tasks.md) with small, testable units
   - Ensure each task is independently verifiable
   - Prioritize tasks for incremental development

4. **Implementation Phase**
   - Implement code following the plan and tasks
   - Maintain clean code principles
   - Follow type hints and documentation standards

## Claude Code Usage

Claude Code serves as the AI architect and developer in this workflow:

- **Specification Creation**: Helps define comprehensive requirements
- **Architecture Design**: Assists in creating clean, maintainable code structure
- **Implementation Guidance**: Ensures adherence to clean code principles
- **Quality Assurance**: Helps implement proper error handling and validation

## Spec-Kit Plus Integration

Spec-Kit Plus manages the specification lifecycle:

- Maintains specification history in specs_history/ folder
- Ensures traceability between requirements and implementation
- Facilitates iterative specification refinement
- Supports agentic workflow automation

## Agentic Workflow Rules

### Development Rules
- No implementation code before completing specifications
- Store every specification iteration in specs_history/
- Generate plan.md after spec approval
- Generate tasks.md with small, testable tasks
- Implement code step by step following the plan

### Code Quality Rules
- Use type hints throughout the codebase
- Use clear function and variable names
- Each feature in a separate function
- No hardcoded values
- Handle invalid user input gracefully

### Architecture Rules
- Follow the specified project structure
- Maintain separation of concerns (models, services, CLI, main)
- Implement in-memory storage only
- Create console-based application
- Use Python 3.13+ standards

## Benefits of This Approach

1. **Clear Requirements**: Specifications ensure all requirements are understood before implementation
2. **Structured Development**: Phased approach reduces complexity
3. **Testable Code**: Small, focused tasks result in testable units
4. **Maintainable Architecture**: Clean separation of concerns
5. **Traceability**: Clear connection between specs, tasks, and implementation
6. **Quality Assurance**: Built-in validation at each phase
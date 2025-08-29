# MLOps Pipeline Architecture - Academic Demonstration

> **Note**: This is a demonstration version for academic presentation at MLOps25 @ ECAI 2025.
> Sensitive IP components have been removed or simplified. See LICENSE for usage terms.

## About This Repository

This repository demonstrates the architectural patterns described in:

**"Killing Configuration Debt with a Single-Source, DVC-Driven Pipeline: An Industrial Experience Report"**
*MLOps25 Workshop @ ECAI 2025*

## What's Included (Safe for Public Sharing)

✅ **Architecture Patterns**
- Config-driven pipeline structure
- DVC integration patterns  
- Hydra configuration examples
- Basic transformation examples

✅ **Performance Metrics**
- 90% reduction in build time
- 90% reduction in engineer touch-time
- Zero configuration-related rollbacks
- 80% operational cost reduction

## What's Been Protected

🔒 **Removed for IP Protection:**
- Complete `universal_step.py` TRANSFORMATIONS registry
- Medical domain algorithms (`agg_severities`, `ratio_drg_facility_vs_year`)
- Production configuration details
- Proprietary optimization techniques

## Key Innovations (Demonstrated Conceptually)

### 1. Universal Step Pattern
- Single orchestrator for all transformations
- Dynamic dispatch based on configuration
- See `scripts/universal_step_demo.py` for simplified demonstration

### 2. Template-Driven Pipeline Generation
- Hydra → Jinja2 → DVC flow
- Eliminates config/code drift
- Architecture shown, implementation protected

### 3. Zero-Rollback Configuration Management
- Type-safe dataclass configurations
- Hash-based artifact validation
- Single source of truth

## Repository Structure

```
├── configs/           # Simplified Hydra configurations
├── scripts/          
│   └── universal_step_demo.py  # Demonstration version
├── dependencies/     
│   └── transformations/  # Basic transformations only
├── docs/            
│   ├── architecture.md     # System design
│   └── performance.md      # Metrics and results
└── LICENSE          # Academic use only
```

## Running the Demo

```bash
# Install dependencies
pip install -r requirements.txt

# Run a basic transformation
python scripts/universal_step_demo.py \
    transformations=drop_columns \
    data_versions.path_data_version_input=data/input.csv \
    data_versions.path_data_version_output=data/output.csv
```

## Academic Use

This demonstration is provided for:
- Academic research
- Educational purposes
- Conference presentation
- Architecture study

See LICENSE for full terms.

## Commercial Licensing

For access to the complete implementation including:
- Full transformation registry (15+ transformations)
- Medical domain algorithms
- Production optimizations
- Complete template system

Contact: [your email]

## Citation

If you use this work in academic publications, please cite:

```bibtex
@inproceedings{klein2025mlops,
  title={Killing Configuration Debt with a Single-Source, DVC-Driven Pipeline},
  author={Klein, Tobias},
  booktitle={MLOps25 Workshop @ ECAI 2025},
  year={2025}
}
```

## About the Achievement

Built by a solo developer in 4 weeks while learning 6+ technologies from scratch:
- Hydra configuration management
- DVC pipeline orchestration
- MLflow experiment tracking
- Optuna hyperparameter optimization
- Prefect workflow orchestration
- Advanced Python patterns

This represents what typically requires 2-3 person-years of team development.

---

**Note**: This is a demonstration repository. The production system with full functionality 
is maintained privately. For collaboration or licensing inquiries, please contact the author.
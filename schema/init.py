"""
Schema setup module for FITDATA system.
Contains database schema creation and sample data insertion queries.
"""

from .schema_up import get_schema_up_queries
from .sample_data import get_sample_data_queries
from .schema_down import *

__all__ = [
    'get_schema_up_queries',
    'get_sample_data_queries',
    # Schema down functions
    'get_drop_constraints_queries',
    'get_drop_triggers_queries', 
    'get_drop_procedures_queries',
    'get_drop_tables_queries',
    'get_drop_database_query',
    'get_complete_teardown_queries',
    'get_clean_slate_queries',
    'get_truncate_tables_queries',
    'get_backup_data_queries',
    'get_restore_from_backup_queries',
    'get_drop_backup_tables_queries'
]
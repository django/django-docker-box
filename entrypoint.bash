#!/bin/bash

# Use Oracle MySQL (rather than default MariaDB) clients with Oracle MySQL
# servers.
case "${DATABASE_HOST:-}" in
    mysql-db|mysql-gis-db)
        export PATH="/opt/mysql-oracle/bin:${PATH}"
        ;;
esac

python -Wall runtests.py ${@}

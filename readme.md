# yellowbox-mssql

Yellowbox service that runs [Microsoft SQL Server](https://www.microsoft.com/sql-server) in Docker for black-box tests. Derived from [Yellowbox](https://github.com/biocatchltd/yellowbox) (`yellowbox.extras.mssql`).

## Installation

```bash
pip install yellowbox-mssql pyodbc
```

`pyodbc` is the default driver and isn't installed with the package. It also needs the [Microsoft ODBC driver](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server). To use another driver, pass `local_driver`.

## Usage

```python
from sqlalchemy import create_engine, text
from yellowbox.clients import docker_client

from yellowbox_mssql import MSSQLService


def test_black_box():
    with docker_client() as client, MSSQLService.run(client) as mssql:
        # the database is created here, and dropped at the end of the block
        with mssql.database("my_db") as db:
            engine = create_engine(db.local_connection_string())
            with engine.begin() as connection:
                connection.execute(text("CREATE TABLE foo (x INTEGER)"))
            engine.dispose()
```

By default, this accepts the SQL Server license terms for the free Developer edition. For any other `product`, pass `accept_eula` yourself.

## License

MIT. See [LICENSE](LICENSE).

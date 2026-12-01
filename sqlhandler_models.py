"""This filename is sqlhandler_models.py. Cloud Configuration Management"""

# setup alembic

"""In your terminal, run the initialization command. This creates an alembic.ini file and an alembic/ folder.
alembic init alembic

4. Create and Run the Migration
Now that Alembic knows about your model and your database credentials, let's create the table.
Generate the migration script (Django's makemigrations):
alembic revision --autogenerate -m "create my_table"

For critical existing databases, this is the safest workflow:
    Autogenerate the Python script (Online): alembic revision --autogenerate -m "create my_table" (This requires an online connection to compare your models to the DB).
    Review the Python script: Open alembic/versions/xxxx_create_my_table.py and ensure there are no drop_table commands.
    Generate the SQL (Offline): alembic upgrade head --sql > migration.sql
    Review the SQL: Open migration.sql and verify exactly what will happen.
    Execute: If the SQL is perfect, you can either run the migration.sql script manually via sqlcmd / DBeaver, OR you can safely run alembic upgrade head (Online) knowing exactly what it will do.

"""

from typing import Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, JSON, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.dialects.mssql import DATETIMEOFFSET # Import the specific MS SQL type


# 1. Define the Base class (Your equivalent of models.Model in Django)
class Base(DeclarativeBase):
    pass

class CcmOrganisation(Base):
    __tablename__ = "ccm_organisation"
    # Primary Key
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    # Datetimes
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    create_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    update_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    # Strings with defaults
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    organisation_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    display_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    directory_customer_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    etag: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    # JSON Data (Stored as NVARCHAR(MAX) in DB, handled as a Python dict in your code)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)

    """Key Design Details for this Model:
    BigInteger: Mapped to your bigint ID field.
    DATETIMEOFFSET: Imported directly from the mssql dialect to perfectly match your DDL and preserve UTC timezone offsets.
    JSON: Even though your database stores this as nvarchar(MAX), using SQLAlchemy's JSON 
    type means you can assign a raw Python dictionary to api_data, and SQLAlchemy will automatically convert 
    it to a JSON string during the INSERT/UPDATE statement to satisfy your ISJSON check constraint.
    server_default=text("getdate()"): This tells SQLAlchemy, "If I don't provide a created_on date in Python, 
    don't insert NULL. Let the SQL Server use its own default." """

class CcmFolder(Base):
    __tablename__ = "ccm_folder"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    create_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    update_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    folder_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    parent: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    organisation_ccm_id: Mapped[Optional[int]] = mapped_column(BigInteger)
    display_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    etag: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    # JSON Data (Stored as NVARCHAR(MAX) in DB, handled as a Python dict in your code)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)

class CcmProject(Base):
    __tablename__ = "ccm_project"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    parent: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    display_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    create_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    etag: Mapped[Optional[str]] = mapped_column(String(50), server_default="")

class CcmProjectStaging(Base):
    __tablename__ = "ccm_project_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    parent: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    display_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    create_time: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    etag: Mapped[Optional[str]] = mapped_column(String(50), server_default="")

class CcmGoogleApi(Base):
    __tablename__ = "ccm_googleapi"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    title: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    summary: Mapped[Optional[str]] = mapped_column(String(5000), server_default="")
 
class CcmGoogleProjectApi(Base):
    __tablename__ = "ccm_googleprojectapi"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    parent: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    project_ccm_id: Mapped[int] = mapped_column(BigInteger)

class CcmGoogleProjectApiStaging(Base):
    __tablename__ = "ccm_googleprojectapi_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    state: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    parent: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    config_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    config_title: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    config_summary: Mapped[Optional[str]] = mapped_column(String(5000), server_default="")
    config_api_data: Mapped[Optional[dict]] = mapped_column(JSON)

class CcmGoogleInstance(Base):
    __tablename__ = "ccm_googleinstance"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    creation_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    status: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    zone: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    machine_type: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    last_start_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    last_stop_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    last_suspended_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    tags_json: Mapped[Optional[dict]] = mapped_column(JSON)
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")

class CcmGoogleInstanceStaging(Base):
    __tablename__ = "ccm_googleinstance_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    creation_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    status: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    zone: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    machine_type: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    last_start_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    last_stop_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    last_suspended_timestamp: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    tags_json: Mapped[Optional[dict]] = mapped_column(JSON)
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")

class CcmGoogleInstanceNetwork(Base):
    __tablename__ = "ccm_googleinstance_network"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_type: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_address: Mapped[Optional[str]] = mapped_column(String(50), server_default="")

class CcmGoogleInstanceNetworkStaging(Base):
    __tablename__ = "ccm_googleinstance_network_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_type: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_address: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    
class CcmGoogleInstanceDiskLicence(Base):
    __tablename__ = "ccm_googleinstance_disklicence"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    licence: Mapped[Optional[str]] = mapped_column(String(250), server_default="")

class CcmGoogleInstanceDiskLicenceStaging(Base):
    __tablename__ = "ccm_googleinstance_disklicence_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    gcp_instance_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    licence: Mapped[Optional[str]] = mapped_column(String(250), server_default="")

class CcmGoogleLoadBalancer(Base):
    __tablename__ = "ccm_googleloadbalancer"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET)
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    gcp_lb_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    region: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_address: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_protocol: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    target: Mapped[Optional[str]] = mapped_column(String(500), server_default="")
    backend_service: Mapped[Optional[str]] = mapped_column(String(500), server_default="")

class CcmGoogleLoadBalancerStaging(Base):
    __tablename__ = "ccm_googleloadbalancer_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    api_data: Mapped[Optional[dict]] = mapped_column(JSON)
    gcp_lb_id: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    project_id: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    region: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_address: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_protocol: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    target: Mapped[Optional[str]] = mapped_column(String(500), server_default="")
    backend_service: Mapped[Optional[str]] = mapped_column(String(500), server_default="")

class CcmTenableStaging(Base):
    __tablename__ = "ccm_tenable_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    etl_filename: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    plugin_id : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    risk : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    host : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    protocol : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    port : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    name : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    synopsis : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    description : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    solution : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    see_also : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    plugin_output : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    asset_uuid : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    ip_address : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    fqdn : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    netbios : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    os : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    mac_address : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    plugin_family : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    host_start : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    host_end : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    first_found : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    last_found : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    host_scan_schedule_id : Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    host_scan_id : Mapped[Optional[str]] = mapped_column(String(50), server_default="")

class CcmDnsZoneStaging(Base):
    __tablename__ = "ccm_dnszone_staging"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    etl_filename: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    rrid: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    owner: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    created: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    encoding: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    zone: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    dname: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    dname_clean: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    type: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    class_dns: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    ttl: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    lname: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    info1: Mapped[Optional[str]] = mapped_column(String(1000), server_default="")
    info2: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info3: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info4: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info5: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info6: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info7: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info8: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    reference: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    server_mask: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    timemask: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    restrict_access: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    monitor: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    dead: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    suspended: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    countflag: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    modified: Mapped[Optional[str]] = mapped_column(String(100), server_default="")

class CcmDnsZone(Base):
    __tablename__ = "ccm_dnszone"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    cmi_configurationitem_id: Mapped[int] = mapped_column(BigInteger)
    rrid: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    owner: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    created: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    encoding: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    zone: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    dname: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    dname_clean: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    type: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    class_dns: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    ttl: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    lname: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    info1: Mapped[Optional[str]] = mapped_column(String(1000), server_default="")
    info2: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info3: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info4: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info5: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info6: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info7: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    info8: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    reference: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    server_mask: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    timemask: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    restrict_access: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    monitor: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    dead: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    suspended: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    countflag: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    modified: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    
class CmiEventLog(Base):
    __tablename__ = "cmi_eventlog"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    updated_on: Mapped[Optional[datetime]] = mapped_column(
            DATETIMEOFFSET, server_default=text("getdate()")
        )
    configurationitem_id: Mapped[int] = mapped_column(BigInteger)
    event: Mapped[Optional[str]] = mapped_column(String(100), server_default="") # eg updated
    description: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    eventsource: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    interaction: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    userid: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    ipaddress: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    event_data: Mapped[Optional[dict]] = mapped_column(JSON)
    fk_int: Mapped[int] = mapped_column(BigInteger)
    fk_char: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    fk_model: Mapped[Optional[str]] = mapped_column(String(50), server_default="")
    configurationitem_id: Mapped[int] = mapped_column(BigInteger)
    ci_description: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    ci_statuslabel: Mapped[Optional[str]] = mapped_column(String(1000), server_default="")

class GwGoogleDevice(Base):
    __tablename__ = "gwa_googledevice"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    device_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    # E.g., 'CHROME_OS', 'WINDOWS', 'MAC_OS'
    device_type: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    serial_number: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    asset_tag: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    last_sync_time: Mapped[Optional[datetime]] = mapped_column( DATETIMEOFFSET, server_default=text("getdate()") ) 
    owner_type: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    model: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    management_state: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    device_id: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    hostname: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    create_time: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    os_version: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    calc_hostname: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    
    # Store the entire Google API dictionary here so you can extract anything in SQL!
    raw_json: Mapped[Optional[dict]] = mapped_column(JSON)
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET, server_default=text("getdate()") )

class GwGoogleDeviceUser(Base):
    __tablename__ = "gwa_googledeviceuser"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_on: Mapped[Optional[datetime]] = mapped_column(
        DATETIMEOFFSET, server_default=text("getdate()")
    )
    name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    device_name: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    user_email: Mapped[Optional[str]] = mapped_column(String(250), server_default="")
    last_sync_time: Mapped[Optional[datetime]] = mapped_column( DATETIMEOFFSET, server_default=text("getdate()") ) 
    first_sync_time: Mapped[Optional[datetime]] = mapped_column( DATETIMEOFFSET, server_default=text("getdate()") ) 
    management_state: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    create_time: Mapped[Optional[str]] = mapped_column(String(100), server_default="")
    
    # Store the entire Google API dictionary here so you can extract anything in SQL!
    raw_json: Mapped[Optional[dict]] = mapped_column(JSON)
    api_lastseen: Mapped[Optional[datetime]] = mapped_column(DATETIMEOFFSET, server_default=text("getdate()") )

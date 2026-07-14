from sqlalchemy import String, Table, ForeignKey, Column, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


package_truck = Table(
    "package_truck",
    Base.metadata,
    Column(
        "package_id",
        ForeignKey("packages.id"),
        primary_key=True
    ),
    Column(
        "truck_id",
        ForeignKey("trucks.id"),
        primary_key=True
    )
)


class Warehouse(Base):
    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_name: Mapped[str] = mapped_column(String(100))
    location: Mapped[str] = mapped_column(String(200))

    packages: Mapped[list["Package"]] = relationship(
        back_populates="warehouse"
    )


class Package(Base):
    __tablename__ = "packages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    package_code: Mapped[str] = mapped_column(
        String(50),
        unique=True
    )

    weight: Mapped[float] = mapped_column(Float)

    warehouse_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("warehouses.id")
    )

    # N-1
    warehouse: Mapped["Warehouse"] = relationship(
        back_populates="packages"
    )

    # 1-1
    waybill: Mapped["Waybill"] = relationship(
        back_populates="package",
        uselist=False
    )

    # N-N
    trucks: Mapped[list["Truck"]] = relationship(
        secondary=package_truck,
        back_populates="packages"
    )


class Waybill(Base):
    __tablename__ = "waybills"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    tracking_number: Mapped[str] = mapped_column(
        String(100)
    )

    shipping_status: Mapped[str] = mapped_column(
        String(100)
    )

    package_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("packages.id"),
        unique=True
    )

    package: Mapped["Package"] = relationship(
        back_populates="waybill"
    )


class Truck(Base):
    __tablename__ = "trucks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    license_plate: Mapped[str] = mapped_column(
        String(50)
    )

    packages: Mapped[list["Package"]] = relationship(
        secondary=package_truck,
        back_populates="trucks"
    )
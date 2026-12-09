from sqlalchemy import Boolean, Float, ForeignKey, Index, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Disease(Base):
    __tablename__ = "diseases"

    code: Mapped[str] = mapped_column(String(120), primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class MedicalTest(Base):
    __tablename__ = "medical_tests"

    code: Mapped[str] = mapped_column(String(100), primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    canonical_unit: Mapped[str] = mapped_column(String(80), nullable=False)


class DiseaseTest(Base):
    __tablename__ = "disease_tests"
    __table_args__ = (
        UniqueConstraint("disease_code", "test_code", name="uq_disease_test"),
        Index("ix_disease_tests_disease_code", "disease_code"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    disease_code: Mapped[str] = mapped_column(
        ForeignKey("diseases.code", ondelete="CASCADE"), nullable=False
    )
    test_code: Mapped[str] = mapped_column(
        ForeignKey("medical_tests.code", ondelete="CASCADE"), nullable=False
    )


class TestAlias(Base):
    __test__ = False

    __tablename__ = "test_aliases"
    __table_args__ = (
        UniqueConstraint("test_code", "alias", name="uq_test_alias"),
        Index("ix_test_aliases_test_code", "test_code"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    test_code: Mapped[str] = mapped_column(
        ForeignKey("medical_tests.code", ondelete="CASCADE"), nullable=False
    )
    alias: Mapped[str] = mapped_column(String(160), nullable=False)


class UnitConversion(Base):
    __tablename__ = "unit_conversions"
    __table_args__ = (
        UniqueConstraint(
            "test_code",
            "from_unit",
            "to_unit",
            name="uq_unit_conversion",
        ),
        Index("ix_unit_conversions_test_code", "test_code"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    test_code: Mapped[str] = mapped_column(
        ForeignKey("medical_tests.code", ondelete="CASCADE"), nullable=False
    )
    from_unit: Mapped[str] = mapped_column(String(80), nullable=False)
    to_unit: Mapped[str] = mapped_column(String(80), nullable=False)
    multiplier: Mapped[float] = mapped_column(Float, nullable=False)
    offset: Mapped[float] = mapped_column(Float, default=0, nullable=False)


class SeedFinding(Base):
    __tablename__ = "seed_findings"
    __table_args__ = (Index("ix_seed_findings_test_code", "test_code"),)

    seed_key: Mapped[str] = mapped_column(String(255), primary_key=True)
    code: Mapped[str] = mapped_column(String(120), nullable=False)
    source_test_code: Mapped[str] = mapped_column(String(100), nullable=False)
    test_code: Mapped[str] = mapped_column(String(100), nullable=False)
    test_name: Mapped[str] = mapped_column(String(160), nullable=False)
    unit: Mapped[str] = mapped_column(String(80), nullable=False)
    low: Mapped[float] = mapped_column(Float, nullable=False)
    high: Mapped[float] = mapped_column(Float, nullable=False)
    sex: Mapped[str | None] = mapped_column(String(12), nullable=True)
    direction: Mapped[str] = mapped_column(String(8), nullable=False)
from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


def utcnow():
    return datetime.now(timezone.utc)


class Report(Base):
    __tablename__ = "reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    stored_filename: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    disease_code: Mapped[str | None] = mapped_column(String(80), nullable=True)
    disease_codes: Mapped[list[str] | None] = mapped_column(JSON, nullable=True, default=list)
    patient_sex: Mapped[str | None] = mapped_column(String(8), nullable=True)
    status: Mapped[str] = mapped_column(String(32), default="uploaded", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
    tests: Mapped[list["ReportTest"]] = relationship(back_populates="report", cascade="all, delete-orphan")
    analysis: Mapped["AnalysisResult | None"] = relationship(back_populates="report", cascade="all, delete-orphan", uselist=False)


class ReportTest(Base):
    __tablename__ = "report_tests"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    report_id: Mapped[int] = mapped_column(ForeignKey("reports.id", ondelete="CASCADE"), index=True)
    test_name: Mapped[str] = mapped_column(String(160), nullable=False)
    test_code: Mapped[str | None] = mapped_column(String(80), nullable=True)
    value: Mapped[float | None] = mapped_column(Float, nullable=True)
    normalized_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    unit: Mapped[str | None] = mapped_column(String(40), nullable=True)
    normalized_unit: Mapped[str | None] = mapped_column(String(40), nullable=True)
    reference_range: Mapped[str | None] = mapped_column(String(100), nullable=True)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    verified: Mapped[bool] = mapped_column(default=False, nullable=False)
    source_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    unit_conversion: Mapped[str | None] = mapped_column(String(80), nullable=True)
    suggestions: Mapped[list[dict]] = mapped_column(JSON, default=list, nullable=False)
    unit_warning: Mapped[str | None] = mapped_column(String(200), nullable=True)
    report: Mapped["Report"] = relationship(back_populates="tests")


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    report_id: Mapped[int] = mapped_column(ForeignKey("reports.id", ondelete="CASCADE"), unique=True)
    engine_label: Mapped[str] = mapped_column(String(120), nullable=False)
    result: Mapped[dict] = mapped_column(JSON, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
    report: Mapped["Report"] = relationship(back_populates="analysis")

"""Export of the markers and LSL samples of a record to an XDF file."""

from plume.decoder.record_reader import RecordReader
from plume.export.xdf_writer import XDFWriter

MARKERS_STREAM_XML_HEADER = """<?xml version="1.0"?>
<info>
    <source_id>plume_xdf_exporter</source_id>
    <name>Markers</name>
    <type>Markers</type>
    <channel_count>1</channel_count>
    <channel_format>string</channel_format>
    <nominal_srate>0.0</nominal_srate>
</info>
"""


def export_xdf_from_record(
    input_filepath: str, output_filepath: str, include_markers: bool = True
):
    """Writes the LSL streams of a record, and its markers as a stream, to an
    XDF file."""
    with RecordReader(input_filepath) as reader:
        with XDFWriter(output_filepath, reader.metadata.start_time) as writer:
            if include_markers:
                markers_stream_id = writer.create_stream(
                    MARKERS_STREAM_XML_HEADER
                )
                for marker in reader.markers:
                    writer.write_stream_sample(
                        markers_stream_id, marker.label, marker.time_s
                    )

            xdf_stream_ids = {}
            for signal in reader.signals:
                if signal.stream_id not in xdf_stream_ids:
                    xdf_stream_ids[signal.stream_id] = writer.create_stream(
                        signal.stream_info.raw_xml_header
                    )
                writer.write_stream_sample(
                    xdf_stream_ids[signal.stream_id],
                    signal.values,
                    signal.time_s,
                )

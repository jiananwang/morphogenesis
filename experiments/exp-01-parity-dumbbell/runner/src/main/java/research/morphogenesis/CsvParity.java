package research.morphogenesis;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.opencsv.CSVReader;
import com.opencsv.CSVReaderBuilder;
import com.opencsv.RFC4180ParserBuilder;
import com.opencsv.enums.CSVReaderNullFieldIndicator;
import com.opencsv.exceptions.CsvException;
import org.apache.commons.csv.CSVFormat;
import org.apache.commons.csv.CSVParser;
import org.apache.commons.csv.CSVRecord;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.*;

/** Raw observation only. No normalization, classification, or inherited rules. */
public final class CsvParity {
    private static final ObjectMapper JSON = new ObjectMapper();

    private static ObjectNode rows(Object values) {
        ObjectNode result = JSON.createObjectNode();
        result.put("status", "returned");
        result.set("rows", JSON.valueToTree(values));
        return result;
    }

    private static ObjectNode failure(Exception exception) {
        ObjectNode result = JSON.createObjectNode();
        result.put("status", "exception");
        result.put("exception_class", exception.getClass().getName());
        result.put("message", exception.getMessage());
        return result;
    }

    private static ObjectNode commons(String input) {
        try (CSVParser parser = CSVFormat.RFC4180.parse(new StringReader(input))) {
            List<List<String>> result = new ArrayList<>();
            for (CSVRecord record : parser.getRecords()) {
                List<String> fields = new ArrayList<>();
                for (String field : record) fields.add(field);
                result.add(fields);
            }
            return rows(result);
        } catch (IOException | UncheckedIOException exception) {
            return failure(exception);
        }
    }

    private static ObjectNode openCsv(String input) {
        try (CSVReader reader = new CSVReaderBuilder(new StringReader(input))
                .withCSVParser(new RFC4180ParserBuilder()
                        .withFieldAsNull(CSVReaderNullFieldIndicator.NEITHER).build())
                .withKeepCarriageReturn(true)
                .build()) {
            return rows(reader.readAll());
        } catch (IOException | CsvException exception) {
            return failure(exception);
        }
    }

    public static void main(String[] args) throws IOException {
        if (args.length != 1) {
            System.err.println("Usage: CsvParity <cases.jsonl>");
            System.exit(2);
        }
        Set<String> ids = new HashSet<>();
        try (BufferedReader input = Files.newBufferedReader(Path.of(args[0]), StandardCharsets.UTF_8);
             BufferedWriter output = new BufferedWriter(new OutputStreamWriter(System.out, StandardCharsets.UTF_8))) {
            String line;
            int number = 0;
            while ((line = input.readLine()) != null) {
                number++;
                JsonNode test = JSON.readTree(line);
                if (test == null || !test.isObject() || !test.path("case_id").isTextual()
                        || test.path("case_id").asText().isBlank() || !test.path("input").isTextual()
                        || !ids.add(test.path("case_id").asText())) {
                    throw new IOException("Invalid case or duplicate id at line " + number);
                }
                String csv = test.get("input").textValue();
                ObjectNode observation = JSON.createObjectNode();
                observation.put("case_id", test.get("case_id").textValue());
                observation.put("input", csv);
                ObjectNode left = commons(csv);
                ObjectNode right = openCsv(csv);
                observation.set("commons_csv_1_14_1", left);
                observation.set("opencsv_5_12_0", right);
                observation.put("raw_equal", left.equals(right));
                if (test.has("expected_rows")) {
                    observation.set("expected_rows", test.get("expected_rows"));
                }
                output.write(JSON.writeValueAsString(observation));
                output.write("\n");
                output.flush();
            }
        }
    }
}

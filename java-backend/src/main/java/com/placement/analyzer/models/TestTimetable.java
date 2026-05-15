package com.placement.analyzer.models;

import lombok.Data;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

@Data
@Document(collection = "test_timetable")
public class TestTimetable {
    @Id
    private String id;
    private String testName;
    private String testDate;
    private String startTime;
    private String endTime;
    private Integer durationMinutes;
    private Integer totalQuestions;
    private String description;
}

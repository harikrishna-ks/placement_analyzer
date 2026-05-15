package com.placement.analyzer.repositories;

import com.placement.analyzer.models.TestTimetable;
import org.springframework.data.mongodb.repository.MongoRepository;

public interface TimetableRepository extends MongoRepository<TestTimetable, String> {
}

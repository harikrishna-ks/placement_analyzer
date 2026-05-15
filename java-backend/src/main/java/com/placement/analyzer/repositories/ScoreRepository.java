package com.placement.analyzer.repositories;

import com.placement.analyzer.models.Score;
import org.springframework.data.mongodb.repository.MongoRepository;
import java.util.List;

public interface ScoreRepository extends MongoRepository<Score, String> {
    List<Score> findByStudentIdOrderByDateDesc(String studentId);
}

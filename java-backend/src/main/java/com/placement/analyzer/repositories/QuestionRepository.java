package com.placement.analyzer.repositories;

import com.placement.analyzer.models.Question;
import org.springframework.data.mongodb.repository.MongoRepository;

public interface QuestionRepository extends MongoRepository<Question, String> {
}

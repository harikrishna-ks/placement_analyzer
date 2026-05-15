package com.placement.analyzer.repositories;

import com.placement.analyzer.models.Company;
import org.springframework.data.mongodb.repository.MongoRepository;

public interface CompanyRepository extends MongoRepository<Company, String> {
}

package com.abhi.ExpenseManager.repository;

import com.abhi.ExpenseManager.model.Expense;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ExpenseRepository extends JpaRepository<Expense,Long>{
    List<Expense> findByMonth(Integer month);
    List<Expense> findByYear(Integer year);
    List<Expense> findByMonthAndYear(Integer month, Integer year);

}

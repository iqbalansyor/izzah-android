package com.iqbalansyori.izzah.domain.repository

import android.app.Activity
import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.model.PlusProduct
import com.iqbalansyori.izzah.domain.model.PurchaseResult
import kotlinx.coroutines.flow.Flow

interface BillingRepository {
    fun observeProducts(): Flow<List<PlusProduct>>
    fun observeEntitlement(): Flow<Entitlement>
    // takes an Activity because Play presents a system dialog; never retain it
    suspend fun launchPurchase(activity: Activity, productId: String): PurchaseResult
    suspend fun restorePurchases(): PurchaseResult
    suspend fun refresh()
}

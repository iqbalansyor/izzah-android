package com.iqbalansyori.izzah.presentation.paywall

import androidx.annotation.StringRes
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.domain.model.BillingError
import kotlinx.coroutines.delay
import org.koin.androidx.compose.koinViewModel

@Composable
fun PaywallRoot(onClose: () -> Unit, vm: PaywallViewModel = koinViewModel()) {
    val state by vm.state.collectAsStateWithLifecycle()
    val activity = LocalContext.current.findActivity()
    var message by remember { mutableStateOf<Int?>(null) }
    var closeAfter by remember { mutableStateOf(false) }

    LaunchedEffect(Unit) {
        vm.events.collect { e ->
            when (e) {
                PaywallEvent.Subscribed -> { message = R.string.paywall_active; closeAfter = true }
                PaywallEvent.StillSubscribedToMonthly -> { message = R.string.paywall_monthly_still; closeAfter = true }
                PaywallEvent.PurchasePending -> message = R.string.paywall_pending
                PaywallEvent.NothingToRestore -> message = R.string.paywall_nothing_to_restore
                is PaywallEvent.PurchaseFailed -> message = if (e.error == BillingError.UNAVAILABLE) R.string.paywall_unavailable else R.string.paywall_failed
            }
        }
    }
    LaunchedEffect(message) {
        if (message == null) return@LaunchedEffect
        delay(if (closeAfter) 2600 else 3200)
        message = null
        if (closeAfter) onClose()
    }

    PaywallScreen(
        state = state,
        message = message?.let { stringResource(it) },
        onAction = vm::onAction,
        onSubscribe = { activity?.let { vm.onAction(PaywallAction.Subscribe(it)) } },
        onClose = onClose,
    )
}

private fun android.content.Context.findActivity(): android.app.Activity? {
    var c = this
    while (c is android.content.ContextWrapper) {
        if (c is android.app.Activity) return c
        c = c.baseContext
    }
    return null
}

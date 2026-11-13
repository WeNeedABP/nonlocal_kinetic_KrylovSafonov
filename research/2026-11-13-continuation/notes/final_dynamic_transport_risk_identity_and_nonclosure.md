# Final sign check: dynamic transport returns the risk endpoint balance

Date: 2026-11-13 UTC. Reconstruction: /root/native_communication and /root.
Status: scoped algebraic nonclosure check, not a new impossibility theorem.
The exact target remains unresolved.

Inputs: PRC/PRC-L, HWT-D e286419e478b8e17bdb269adf5c67a90d48a060d,
PRC-T v2 01d865c78150257734c8a7e86da6659aef12fd56,
BUI bd07ccdd709b262bd5ed291d092da4fb573a9204 and
PRC-C d9abebd4ad91abb312fcdf3819f3826178b905ae.

## Exact binary spatial-label identity

Keep the SAME original population and unrestricted binary posterior u_I.
Write e=barU-u_I, Ebar=E_N e^2 and
Jbar=E_N[-G^-1 L_q(G e^2)].
With reverse variable tau=T-t, the full product rule reads
Ebar' = Jbar-Sbar-E_N[2 e TbarU]+2 E_N[e partial_t u_I].
The explicit posterior derivative is at fixed observation O.
Sbar is the literal source receiving loss for this same label/predictor.

HWT-D pays the signed integrated transport term. Conditional orthogonality
E_N[I-u_I|O]=0 identifies the last term with
E_N[(barU-I) partial_t u_I].
HRP gives the actual current mean error, and PRC-T plus BUI pays its
time-score product at a fixed positive observation floor.
All these statements hold on the exact source-to-fine prefixes and retain
the source and fine endpoint. The zero initial population has Ebar=0.

Thus the unweighted identity is
integral Jbar = integral Sbar-Ebar(tau_f)+o(1).
For w(tau)=exp(-C tau), integration by parts gives
integral w Jbar = integral w Sbar+C integral w Ebar
                  -w(tau_f)Ebar(tau_f)+o(1).
The fixed smooth exponential multiplier is admissible; its derivative
cost is exactly the displayed risk-clock term.

## Why this is not the missing sign

To infer integral wJbar<=C integral wEbar+o(1) from that identity would
require integral wSbar<=w(tau_f)Ebar(tau_f)+o(1). This is already the desired
positive source-to-fine lower bound. Inferring it from the same equality
would be circular. The actual nonstationary population does not make
-E_N[G^-1 L_q(G e^2)] a signed Dirichlet form.

NTS v3 cdc3c5b6da6270dee0e66638c287ec021a09148b pays the analogous explicit
harmonic-posterior time derivative, using E_N[U-u_U|O]=0. This removes
that term if the full corresponding weak-product passage is written out;
it still cannot change the sign of the same residual generator current.
No complete harmonic weak-product theorem is asserted here beyond
the existing NTS time-score statement.

## Correct physical mark range

The unproved PRC/PCC6 term is exactly
integral p(dO) integral_(0<|w|<=1)
 Cov_N(I,q(x,v,w)|O) delta^2_(tau w,w) u(O) nu(dw).
It is the SMALL-mark conditional covariance. The complete large action
is kept separately as its bounded original outgoing rate times risk
minus the TRUE large receiving loss. Original q and its covariance are
even; the ground-transformed Q_G need not be even.

PCC6's weighted-prefix upper payment by the retained negative forms,
a structural risk clock and native-vanishing error remains the next
mathematical obligation. No generic negative result about its solvability
is inferred from this identity check.

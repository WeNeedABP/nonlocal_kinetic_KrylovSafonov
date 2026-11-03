# Independent audit of the logarithmically inflated amplitude wedge

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated upper-band, critical-product and
normalized-energy conclusions.

Read `entropy_log_inflated_characteristic_wedge.md` in full, frozen Git
blob `a516bd5fb2e7b2b0502eac421e780a1872c18072` (LIW). The exact ASR
localized balance and its cutoff terms are preserved, while the upper
amplitude is changed from B h^sigma to
U=L[log(1/h)]^k. No natural-amplitude trace conclusion is claimed.

For kappa=1+sigma, W=(A/kappa)h^kappa(S^k-1) gives

    W'/W=[kappa-k S^(k-1)/(S^k-1)]/h

exactly. For sufficiently large S this is comparable to 1/h, L<=U/4,
and U<=C0 h^sigma. Thus every amplitude used remains inside HCT5's
already paid local-risk wedge. The lower characteristic face still
cancels because L'=A h^sigma.

The amplitude response calculation has coefficient
h^sigma/W comparable to 1/(h S^k), and logarithmic width log(U/L)=k log S.
Its main integrated bound is therefore
S^(-beta) sqrt(log S)/(h S^k). The actual cutoff-telescope remainder
has the displayed factor h^(kappa/2-1), integrable in dh because
kappa>0. The amplitude-monotonicity cutoff term is U/h, of size
h^sigma S^k, also integrable. No local risk has been substituted into
an unlocalized response.

After the S^eta multiplier, the true four-face calculation is unchanged
from ASR. Its weight derivative costs integral S^(eta-1-beta)dS,
finite exactly on the stated side eta<beta. The principal response
cost is integral S^(eta-beta-k)sqrt(log S)dS, finite under
k>1+eta-beta. Its tail has the power and square-root logarithm in LIW8.
The initial-time face and all remaining cutoff terms have exponentially
decaying h factors and fit the stated H^epsilon0 remainder. The bound
is uniform on the actual sharp window, including h0=alpha^p.

For 1-beta<eta<beta, weighted Cauchy--Schwarz gives LIW10 directly:
the other square is integral S^(-eta-beta)dS. This verifies critical
1/h square-root summability at the SAME inflated observation and band.
The actual residual response has the smaller factor 1/(h S^k), as
claimed. The restarted bounded-color proof of ASR7 gives differential
energy U D_chi/h, and substitution of U converts it to
S^k h^sigma D_chi in dh. The note correctly does not add a further
1/h to that physical projected energy.

Finally, the two-surface identity has the exact sign

    D0 Delta=T_chi(L)-T_chi(U)-W' partial_a r_chi(U).

The derivative term at U is paid by the new normalized energy and its
explicit cutoff correction. D0 Delta remains a true band-risk derivative;
its integrated smallness is not total-variation control. Neither absolute
natural-current integrability, fixed-H contraction, nor full-phase
vertical-energy transfer follows from the displayed bounds. The audit
preserves those exact remaining obligations.

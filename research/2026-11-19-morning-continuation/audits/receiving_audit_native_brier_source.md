# Independent audit of NBC32 version 1

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Source: ../notes/native_brier_current_and_source_absorption.md
Frozen source blob: 7715d914075df2823ed03ce922c273fa4f9610ba.
Verdict: **NO_GAP_FOUND in the stated same-law auxiliary scope**.
This is a written audit, not formal verification.

## 1. Original-law and source inputs checked

I read the complete candidate, CPB version 2 at blob
9c264371414cff9e6206dfe9c9abb6c36147c00d, and its independent audit at
790be0c49ec3f659b2bcf76c9f001b2d94eb2b86.

CPB11 supplies the stopped clipped native label in [0,1], with expected
drift variation, full martingale bracket, and near-bit error all bounded
by O_T(alpha)+o_j(1) on each fixed strip. The actual exit jump and
overshooting value are retained. The label is allowed to depend on
history after exit; it is not identified with a function of the
continuing phase. CPB's strict future buffer and fixed-alpha classical
limit are also explicit.

NBC uses these inputs on the same actual common row. It does not transfer
the original clipped-label estimate to a repeatedly reselected contact
label or a separate union-envelope law.

## 2. Product source and signed Brier current

For the purely discontinuous martingale label plus continuous predictable
finite-variation part, the jump product term is exactly
D_F Delta_w phi. The weak source in NBC3 therefore has the correct
actual receiving increment and sign. The common physical row acts
componentwise on the phase marginal and the first-label moment, since
it depends on the current physical state and mark, not on a hidden color.

For Phi(P,Q)=Q^2/P, the gradient is (-u^2,2u).
I expanded the physical current independently and recovered

    J_phys=-D_b-C_cov,
    C_cov=int Delta_w u Delta_w(P e_w) nu(dw)dy.

The algebraic identity
2 Delta(Pbu)-(u'+u)Delta(Pb)=(P'b'+Pb)Delta u
is exact. The coefficient covariance remains at the SAME physical mark.
Reversing that mark and translating the endpoint gives the outgoing
form NBC6 because the observed row is even in w.

## 3. Native source payment

The full correction to the posterior variance is

    2E[(F-G_h(Z))dB]
       +E int k[D_F^2-2D_F Delta_w G_h(Z)]nu(dw)dt.

The favorable bracket term is present before estimating the mixed term.
Since F and G_h both lie in [0,1], the finite-variation contribution
is bounded by twice the original variation budget.

Translation of the same observation kernel gives
Delta_w G_h(z)=int K_h(y-z)Delta_w u(y)dy.
Jensen and the pointwise bound
k/(k-a)<=ell/(ell-a)
give exactly NBC8. There is no copied prior and no observer score.
The Young inequality with coefficients eta/c_a and c_a/eta then
produces NBC9 with its stated constants.

This payment is independent of h and of the number of physical marks.
A common time weight must remain on the source budget, and an additional
nonintegrable age weight would still need payment; the source says so.

## 4. Triangular observer and native faces

TAF32 gives the positive identity
C_h-A_h=(m/h)M_h. Combining it with the physical Brier current and
the full live-label source gives exactly the variance sign in NBC10:

    (partial_t-partial_h)R
      =(m/h)D_(M_h)+D_b+C_cov+N_live.

Consequently NBC11 has the correct lower-bound sign after native-source
absorption. Its source terms are measures when necessary, not presumed
pointwise densities. Full marks and any spatial-cutoff boundary
current remain explicit in the limiting convention.

I also checked the error comparisons. The two second moments differ
by at most 2E|F-I|, and the two observed squared conditional means
differ by the same bound. Thus NBC12's factor 4 is valid at every
observer age. At fixed classical j, the continuous phase estimator
gives the fine risk bound by the actual exit probability; it supplies
no rate uniform in j for a moving fine floor.

## 5. Remaining mathematical obligation

The note pays every new live-label source contribution while retaining
the genuine signed covariance current. It does not show that the
covariance current is nonnegative, absorbed, or controlled over a
positive physical-time strip. A frozen snapshot bound would miss the
known spatial-label obstruction. The required physical-history
comparison, with entrance, terminal, fine and exit faces, remains
exactly the open interface stated in Section 6.

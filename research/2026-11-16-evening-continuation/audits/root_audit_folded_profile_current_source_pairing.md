# Root audit of the folded-profile pairing with the current source posterior

Date: 2026-11-17 UTC. Reviewer: `/root`.
Candidate: `../notes/native_folded_profile_pairing_with_current_source_posterior.md`.
Version: FPT26 v2, Git blob **52a197b9a4504b19e272aa8375aeb26b85d99c35**.
Verdict: **NO_GAP_FOUND in the quantitative test class and exact residual ledger**, conditional on the explicitly cited inherited native construction and its stopped sharp-process estimates. The fresh source gate remains open.

The complete candidate was read in two consecutive sections. The reviewer reconstructed its new transport identity, moment exponents, posterior test bounds, clipping formula, and source commutator. This is not a new audit of every earlier CPB/RRP/GSM construction. The reviewer requested the folded-profile direction; the derivations below were checked separately from the author's argument.

## 1. The process and the source remain distinct

The old stopped process is the bounded path variable `F_t=f(t wedge tau_*,Z_(t wedge tau_*))`. It is frozen after the original stop, whereas the natural process and its ordinary parents continue. The fresh test field is `f(t,X_t,v)` under the literal independent receiver `eta(v)dv`. FPT never identifies these objects after stopping. The receiving source is the product of the ordinary spatial marginal and eta, with its original immutable bit and birth fiber.

For the stated inherited original-law drift and jump-square bounds, changing to the natural prefix introduces the predictable bracket with g. In its expectation the terminal factor g cancels the denominator of the natural correction. Cauchy--Schwarz uses the full jump-square of the stopped field and the bounded full jump-square of g. It gives `O(sqrt(delta))` drift variation without a positive lower bound on g. The same applies to the stopped fold, whose Lipschitz jump bound and concave compensator give the inherited estimates asserted in Section 2. This is a parent-path estimate, not a fresh-source derivative estimate.

Binary affinity verifies the fresh error exactly: `int eta |f-I|=|int eta f-I|` for a fixed bit. Together with the old stopped error it gives the time-integrated FPT5 under the literal source, including parents that have already stopped. No survivor conditioning is present.

## 2. Product integration and the required moments

At fixed fresh v, `A(t,X_t,v)` is a finite-variation process. Its differential is `T_p A dt`, since the old position has derivative p, and it has no jump bracket with F. Applying the product rule to `A(f(t,X_t,v)-F_t)` and then taking expectation gives exactly

    int E[A T_p f]
      = [E A(f-F)] + E int (int eta A) dB_F
                        - int E[(f-F) T_p A].

The sign of each term in FPT7 is therefore correct. Ordinary smooth localization suffices at fixed classical stage; smooth clipping also gives the displayed clipped-chain identity. This operation never applies a fresh velocity generator to f.

The separated test hypotheses are essential. They give `|T_p A|<=M(1+|p|+|v|)`, not a product of the two velocities. The natural prefix bounds the parent's q-th moment for every `q<m=d+sigma`, and eta has moments below `d+2sigma`. Both cutoffs exceed one. Choosing a single q above one and applying Holder to bounded error gives the exponent `1-1/q` claimed in FPT8. No independence of the error and either velocity is used. The endpoint primitive is retained; an integrated source error does not give a pointwise endpoint estimate, and the candidate correctly requires averaging or compact-time tests.

## 3. The current posterior is an admissible deterministic test

After the actual laws are fixed, the source posterior Z is deterministic and independent of the old parent velocity as a test variable. Its physical time derivative follows from the ordinary spatial continuity equation: the parent velocity generator acts on no variable in this marginal. Convolution with the actual joint-copy kernel therefore bounds the source matrix derivative by a kernel spatial derivative times `E|p|`.

The global periodic matrix floor makes the differentiated Sylvester equation invertible, with polynomial losses in the positive copy floor and period. The age derivative additionally differentiates the actual copy generator and the explicit shift `tau v`. Paired small marks need two bounded feature/output derivatives; the full large tempered rate is finite. Receiver integration has a first moment. At the final fixed receiver, the explicit shift contributes the allowed factor `1+|v|` to the time derivative, while the spatial derivative remains unweighted. These observations justify the finite polynomial test class stated in FPT11, without differentiating the rough physical row.

The new polynomial exponent must be added to the finite schedule constraints. FPT explicitly allows choosing a smaller positive rho before the native limits. It does not claim that an old numerical schedule automatically pays the new derivatives.

## 4. The affine fold and clipping corrections

At a bit, `B_Z+A_Z I` is exactly the matrix squared loss because `I^2=I`. Both f-I and its clipped fold are bounded by a structural multiple of the fresh bit error. This verifies the integrated primitive estimate FPT12. It supplies no signed estimate on the derivative of that primitive and no arbitrary weighted trace.

For the raw fold, the affine product rule has only the mixed square `Gamma_q(A_Z,W)`, not a square of W alone. The field-only contribution in FPT16 is favorable when `Cc>C1+1`, with the exact original good-sender/box scope. It is not legitimate to apply that pointwise inequality to every fresh source state without its scope and corrections.

The clipping algebra was checked directly. Write `l=(-W)_+` and `r=(W-1)_+`. Then

    f=W+l-r,       H_f=H_raw+l+r.

Their generator chain rules have nonnegative convex jump remainders `K_-` and `K_+`. Away from the clipping levels, `A_q f=a_cl A_q W+K_--K_+`, and the corresponding fold correction has derivative `(a_cl-1)s A_q W+K_-+K_+`. Substitution gives exactly FPT19, including the two nonpositive coefficients `A_Z-C` and `-A_Z-C`. The natural product rule separately retains `g^-1 int q Delta g Delta F` and the natural mixed bracket. Neither is automatically paid at a fresh receiver by the old parent estimate.

## 5. The residual cannot be discarded

For a deterministic receiver test phi independent of the old velocity p, differentiating the literal source acts by `partial_t-partial_tau+p dot grad_x`. Adding and subtracting the receiver generator gives FPT20--21 with

    C_B[phi]=E_B[(p-v) dot grad_x phi-L_Q phi].

In particular the sign before `L_Q` is negative. Applying this to the small-amplitude corrector `A_Z(f-I)-C H_f` yields FPT22--23 by the full product rule. The favorable fresh field contribution is consequently subtracted in the source commutator. Its appearance in both places cannot be used twice. Smallness of the corrector's expectation only bounds its primitive and appropriately controlled integration-by-parts terms.

The unchanged old-parent flux in FPT14 also has the correct origin: the literal source transports with p while the receiving copy characteristic transports with v. Replacing the bit by f in this flux has a polynomial test times a velocity-weighted bit error, which the same moment argument pays. The leading flux itself survives. Common-level killing adds receiving exit losses but does not repair this transport mismatch or create a new lower bound for the surviving generator.

The candidate therefore identifies a legal current-posterior test and the exact unclosed fresh commutator. It does not prove JSG14, FPR16, a new occupation theorem, or the unrestricted target.

# A joint copy-velocity frame and exact covariant copy absorption

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **JCF26**, version 1.
Status: complete auxiliary frame/ledger and instantaneous product estimate;
independent audit required. No signed source estimate or native recent-current
refit is asserted.

The same ballistic copy can be recorded together with its driving velocity.
Using that velocity in the bounded feature makes physical and copy jumps
rotate the feature in exactly the same way. The copy then costs a fraction
of the actual physical square, with full physical tails retained. This
does not use a second copy of NCM's negative feature reaction.

## 1. Same actual law, same copy, a different recorded feature

Fix a native stage, with c=L-tau and 0<tau<=1. The unchanged recent laws
nu_(i,c), i=0,1, solve

    partial_c nu_i=A_c^*nu_i+kappa(B_i-nu_i),
    B_i(dx,dv)=m_i(dx)eta(v)dv,    kappa=1/h.

All source/seed/birth records and the actual natural law are those of
NLA/HVR. The physical row is

    Q(c,x,v,w)=q(c,x,v,w)g(v+w)/g(v),
    lambda<=q<=Lambda,    q(c,x,v,w)=q(c,x,v,-w),
    g(v)=constant*<v>^(-m),    m=d+sigma,
    nu(dw)=c_(d,sigma)|w|^(-d-sigma)dw,    0<sigma<2.

Natural canonical drift is included in this symmetric-PV convention.
The velocity coordinate of the actual process is still V.

Let S be the SAME independent symmetric Levy process driving the
tempered ballistic copy, with full Levy measure

    A0 ell(w)nu(dw),    ell(w)=<w>^(-m).

Record both

    S_tau,    W_tau=int_0^tau r dS_r.

The physical observation is unchanged:

    Y_tau=X_c+tau V_c+W_tau.                              (JCF1)

The new bounded feature is

    Psi_tau=psi(V_c+S_tau),
    psi(u)=(1,a beta(u))/sqrt(1+a^2),    0<a<1,
    beta(u)=d^(-1/2)(cos u_1,sin u_1,...,cos u_d,sin u_d).
                                                               (JCF2)

Thus |Psi_tau|=1. Write T_w for the commuting orthogonal rotation
satisfying psi(u+w)=T_w psi(u). It fixes the first coordinate. Both a
physical velocity jump w and a jump w of S rotate Psi by T_w and shift
the observation by tau w. We have NOT used psi(V+W_tau/tau): the latter
would have an additional normalization drift.

## 2. A legitimate fixed observation regularization

For the exact classical derivation, optionally add one independent,
time-independent observation variable Xi_delta with density

    J_delta(y)=delta^(-d)J(y/delta),
    J>0,    integral J=1,    |D^j J_delta|<=C_j delta^(-j)J_delta,

for j=1,2 (a normalized Student density suffices). Set
O_tau=Y_tau+Xi_delta. The variable Xi_delta is fixed through the tau
evolution; its density has no tau derivative. Below delta>0 is retained
unless a limit is explicitly stated.

Let M_i(y) be the matrix density of

    E_(nu_i,copy)[Psi_tau Psi_tau^T J_delta(y-Y_tau)],

let M=M_0+M_1, and let W(y) be its symmetric Bayes predictor:

    MW+WM=2M_1,    W=W^T,    0<=W<=I.

The same notation with delta suppressed is used throughout this note.
The relative derivatives of J_delta give, for every vector z,

    |z^T D^j M_i z|<=C_j delta^(-j)z^T M_i z.

SPD therefore gives global first and second Euclidean derivative bounds
for W at each fixed delta. This is a positive matrix-form argument. No
relative derivative estimate for the joint density of (S_tau,W_tau) is
being presumed.

On a nonzero fiber M is positive definite. Indeed S_tau has full support,
J_delta is strictly positive, and the coordinates of psi are linearly
independent trigonometric functions. For a nonzero vector z, the function
z dot psi is nonzero on some open set. This proves strict positivity of
its integral. Zero-total-mass fibers may be omitted.

Write

    e_i=(iI-W(O_tau))Psi_tau,
    R=E|e_I|^2,
    Delta_w W(y)=T_w^T W(y+tau w)T_w-W(y),
    D_Q(W)=E int Q(c,X,V,w)|Delta_w W(O_tau)Psi_tau|^2nu(dw).
                                                               (JCF3)

SMB's fixed cone comparison still applies pointwise and after integration:

    ((1-a^2)/(1+a^2))^2 B(P_0,P_1)<=R<=B(P_0,P_1),

where P_i are the corresponding scalar observation densities. The proof
uses only the cone containing every Psi_tau, and does not require Psi_tau
to be a deterministic function of the actual V alone.

## 3. Exact immutable ledger

At a jump of S, its joint state changes as

    (S_tau,W_tau)->(S_tau+w,W_tau+tau w).

This is the exact time-inhomogeneous generator of the joint copy. There
is no further drift in S_tau. At a physical velocity jump, S_tau is held
fixed and V changes by w. In either case the squared loss after the jump
is

    |e_i-Delta_w W(O_tau)Psi_tau|^2.

The ordinary physical transport cancels the explicit derivative of
X_c+tau V_c exactly, as in HVR/NCM. The feature has no explicit tau
dependence other than the actual V and the joint copy S just accounted
for. The derivative of W drops out by symmetric least-squares
stationarity.

Physical time runs backwards, while copy time runs forwards. Hence

    R'=H_Q(W)+C_cov(W)+S_I,

    H_Q(W)=2 E e_I dot PV int Q Delta_w W Psi_tau nu(dw)-D_Q(W),

    C_cov(W)=E int A0 ell(w)|Delta_w W Psi_tau|^2nu(dw),

    S_I=kappa[R-E_(B,copy)|(I I-W(O_tau))Psi_tau|^2].       (JCF4)

The copy's linear term vanishes at its CURRENT predictor: for each y,w,
Delta_w W(y) is symmetric and

    sum_i E_(i|y) e_i dot Delta_w W(y)Psi_tau=0.

The copy rate is independent of all latent variables, so it can be
factored out of this stationarity identity. In the source term the
predictor remains W; it has not been replaced by the source's own
predictor. The notation I I there means the scalar color I times the
identity matrix.

At fixed delta, small marks are justified by the global C^2 predictor
bounds and the original paired convention. Full large-mark rates are
uniformly finite for both the actual natural row and the copy. Bounded
test exhaustion justifies the same actual-law ledger. No first moment
of V is needed after the focal transport cancellation.

## 4. Full-mark domination at the actual current predictor

Peetre's elementary inequality <v+w><=sqrt(2)<v><w> gives

    Q(c,x,v,w)>=lambda*2^(-m/2)ell(w)                    (JCF5)

for EVERY v,w. Therefore, at the same actual joint law and same W,

    C_cov(W)<=gamma D_Q(W),
    gamma=2^(m/2)A0/lambda.                              (JCF6)

Choose A0 once, before h, delta, copy floors and native limits, so that
gamma<=1/4, together with the previously required structural copy
smallness. This is an all-mark inequality, not a small-mark truncation.

The whole physical current H_Q already contains the feature reaction of
the ordinary NCM decomposition. JCF4--6 absorb the copy directly against
its physical square and never reuse that reaction. Thus the bookkeeping
obstruction identified in PCM Section 6 is avoided for this new frame.

## 5. Full-tail paired-current reduction and true product source

The DOP/PCM proof applies verbatim with Psi_tau in place of psi(V): its
only feature properties in the full-tail/ground-ratio reduction are the
fixed sender vector and the covariant jump formula. Consequently

    H_Q(W)+C_cov(W)
      <=C R+2 E int_(|w|<=1) q e_I dot S_w W Psi_tau nu(dw)
            -(1/2-gamma)D_Q(W),

    S_w W=(Delta_w W+Delta_(-w)W)/2.                    (JCF7)

For a literal product source B_i=m_i tensor eta, let N_i be its joint-copy
matrix densities and Z its OWN symmetric predictor. Its precise
covariant translation identity is

    T_w^T N_i(y+tau w)T_w
      =int m_i(dx)eta(v+w)dv E_copy[
          psi(v+S_tau)psi(v+S_tau)^T
          J_delta(y-x-tau v-W_tau)].                    (JCF8)

This follows by replacing the old physical velocity by v+w while
holding the same copy (S_tau,W_tau) fixed. Independence of the literal
product receiver and copy is used here. It would not be valid for an
arbitrary evolved recent law.

Thus the exact source perturbation is again eta(v+w)/eta(v), with its
bounded first and second relative derivatives for |w|<=1. TCM's weighted
first score and PCM's weighted SECOND score give, in the source's own
matrix metric,

    Tr[(Delta_w Z)N(Delta_w Z)]<=C|w|^2 R_B(y),
    Tr[(S_w Z)N(S_w Z)]<=C|w|^4 R_B(y).                 (JCF9)

Their constants are independent of tau, delta, the spatial measures,
and conditional matrix condition numbers. The same proof includes the
copy variables in the latent measure and differentiates only eta.

Cauchy--Schwarz with the actual q at the source sender then pays JCF7's
paired term by C integral R_B. Hence, for gamma<=1/4,

    BOX:
    H_Q^B(Z)+C_cov^B(Z)
         <=C integral R_B(y)dy-(1/4)D_Q^B(Z).            (JCF10)

This is a complete instantaneous PRODUCT physical-plus-copy estimate
with full tails. It does not assert that the native recent law is a
product or that its current predictor W equals Z.

## 6. The live harmonic square and its honest copy debit

Let U(c,z) be the same bounded native future harmonic reward as in HVR
and CMH. Form C_U=E[U Psi Psi^T J_delta], and let W_U solve
MW_U+W_U M=2C_U. Put

    e_U=(U I-W_U)Psi,
    V_U=E|e_U|^2,
    D_U=E int Q |Delta_w U Psi-Delta_w W_U Psi|^2nu(dw).

The same orthogonality calculation as CMH yields

    V_U'=2 E e_U dot PV int Q Delta_w W_U Psi nu
                   -D_U+C_cov(W_U)+S_U,

    S_U=kappa[V_U-E_(B,copy)|(U I-W_U)Psi|^2].           (JCF11)

There is no extra Gamma(U,psi) debit: psi is transported by the same
orthogonal rotation, and the actual equation (partial_c+A_c)U=0
cancels the first-order Delta U term. The copy does not change U.

Copy absorption into the harmonic square has a real additional cost.
Since |Psi|=1,

    |Delta_w W_U Psi|^2
       <=2|Delta_w U Psi-Delta_w W_U Psi|^2+2|Delta_w U|^2,

so exactly

    C_cov(W_U)<=2gamma D_U+2gamma E_nu Gamma_Q(U),

    -D_U+C_cov(W_U)
       <=-(1-2gamma)D_U+2gamma E_nu Gamma_Q(U).          (JCF12)

Here Gamma_Q is the complete actual natural-law energy. For the genuine
native counted construction its inherited time-integrated budget is
C d_native/h. This is the EXISTING recent-law work, not a fresh product
receiver energy trace. JCF12 by itself does not give the sign of S_U or
an immutable source-minus-square transfer for the new feature.

## 7. Regularization limits and what is not claimed

For each positive delta, JCF4 and JCF11 are exact ledgers of a specified
auxiliary observable on the same actual law, and JCF6--10 are uniform in
delta. Keeping this explicit delta is already a valid construction;
there is no unsupported invocation of joint copy scores.

At a fixed positive tau, the unregularized scalar output has a density,
because W_tau has the TBC density k_tau. Its positive matrix measures
therefore have integrable densities. Approximate-identity convolution
gives M_i^delta->M_i in L1. The optimized risk is Lipschitz in the pair of
matrix densities in trace norm, since 0<=W<=I and each squared loss
matrix has operator norm at most one. Thus the integrated risks converge.

Passing a complete unsigned small-mark current or the signed source
through delta downarrow0 still requires the corresponding paid estimates
or a justified weak limit. No such passage is assumed to transfer the
instantaneous product estimate to an arbitrary recent predictor. In
particular, the new augmented source refit, the literal signed source,
and the native face ordering remain obligations. We do not import CMH's
old feature-dependent floor estimates unchanged.

## 8. Provenance and scope

- NLA, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`;
  HVR, `../../2026-11-13-continuation/notes/harmonic_variance_reduction_and_product_reset_commutator.md`,
  `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
- TBC, `../../2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`, supplies the unchanged
  actual copy; it does not supply a claimed joint relative-score bound.
- SMB26, `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`;
  SPD26, `9f91e89ce958d58bcdccc88fe028b9cd2c4577c2`;
  TCM26, `692bc2ad4ff78ef45445ee8c54dc2b738383fdbf`;
  PCM26, `6f44c45064f1987cbf41b9b9d4767a5a182c7515`;
  CMH26, `ece10b6c64e45854f611956a78cc6b119b845232`.

The new point is the explicit joint-copy feature psi(V+S_tau), the exact
matched copy rotation, and its all-mark domination by the actual natural
row. The symmetric-predictor algebra, scalar full-tail mechanism,
product-relative-score method and harmonic full-square identity have the
provenance just stated. This is not a new target regime or a proof of
unrestricted kinetic communication.

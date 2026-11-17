# Root audit of the compact velocity weight and full native risk

Date: 2026-11-17 UTC. Reviewer: /root.
Candidate: CVW26 v1,
../notes/challenge_compact_velocity_weight_and_full_native_risk.md.
Frozen candidate blob: 70a73cf3bcb9ca8dbc6b3326fccea61e59afba4f.
Verdict: **NO_GAP_FOUND at the universal smooth compact subeigenweight
and exact same-law weighted-current scope.**

The complete candidate was read. Root had checked an earlier informal
current with a sender-weighted last square; the author correctly pointed
out the missing jump product term and froze the RECEIVER-weighted
identity below. This audit reconstructs that corrected identity. Root
also supplied the exact SPH/NBB/DKB provenance references; the compact
boundary proof and its smoothing were reconstructed here independently
from the frozen text.

## 1. Universal boundary barrier and smoothing

For psi=g(1-|v|^2/R^2)_+^p, with sigma/2<p<sigma and
p>sigma-1, its boundary-collar size is comparable to delta^p.
Marks smaller than delta/2 have negative second difference at most
C delta^(p-2)|w|^2. Every other negative second difference is at
most 2 psi(v). These bounds give the ENTIRE negative mass
C delta^(p-sigma), including the large receiving tail.

An inward cone between K delta and a fixed r_0 gives a positive
second difference at least c|w|^p, uniformly for p in a fixed
interval bounded away from zero. Its integral is

    c[(K delta)^(p-sigma)-r_0^(p-sigma)]/(sigma-p).

Choose p sufficiently close to sigma first, then make the collar
sufficiently thin. The positive lambda coefficient dominates the
negative Lambda coefficient there. Outside the ball, all receiving
values are nonnegative. On the remaining interior compact set,
psi has a positive minimum and its paired operator is bounded below.
This proves the universal lower subeigenvalue inequality with
structural constants at the fixed R.

The stated boundary-layer L1 second-difference estimate justifies
absolute Fubini for convolution: an exponent strictly between sigma
and min(2,p+1) exists because p>sigma-1. The boundary's possible
positive infinite pointwise operator is on a null set; its positive
collar singularity is locally integrable. Freezing one arbitrary
multiplier a(w) at the departure before convolving the TEST gives
L_a psi_n>=-C psi_n. This does not translate a state-dependent row
or differentiate q.

The bounded logarithmic derivative of g gives psi_n<=exp(C_g/n)g.
The rescaling in CVW therefore gives 0<=h_n<=1, the compact support,
and the positive inner-core lower bound. For CVW3, use uniform smooth
approximation on |v|<=R/2; outside that core the displayed
C_p min(|v|^2/R^2,1) term can dominate one. A false global
O(1/n) rate for a boundary Holder profile is not needed.

Ground conjugation retains the same original row and bounded full
ground potential, hence L_Q h_n>=-C_R h_n. The uniform C^alpha
modulus, alpha>sigma/2, pays the small-mark jump square on a fixed
departure compact set. Outside a larger ball, only marks landing
in the weight's compact support contribute, and
g(u)|u-v|^(-d-sigma)/g(v)<=C_R g(u). This proves the global uniform
Gamma_Q h_n bound with all receiving marks.

## 2. Exact weighted live-field collision

At a fixed observed y, let e(v)=U(v)-u_h(y). The product identity is

    L_Q(h e^2)-2h e L_Q U
      =e^2 L_Qh+2e Gamma_Q(h,U)
                       +int Q h(v+w)|Delta_w U|^2 nu(dw).

Indeed the ordinary h(v)Gamma U term and the extra
int Q Delta h |Delta U|^2 combine into the RECEIVING h(v+w).
The canonical drift obeys the usual differential product rule and
introduces no additional square. Holding y fixed through a physical
velocity jump is appropriate for this raw-X observation.

The current optimizer envelope cancels its derivative. The full
reverse collision is therefore exactly CVW10. Its first term is at
most C_R E[h e^2]=C_R R_h. Since 0<=U,u_h<=1,

    |E[e Gamma_Q(h,U)]|
       <=(E Gamma_Qh)^(1/2)(E Gamma_QU)^(1/2).

The first factor is bounded by the actual finite mass and CVW1.
Thus CVW11 retains the negative RECEIVER-weighted work and uses
only the actual ordinary harmonic work for the mixed term.
No independent product-source energy is substituted. The stated
time-integrated square-root bound follows from Cauchy--Schwarz.

At each fixed smooth n and native index, h_n and its full generator
are bounded, and the actual bounded backward field supplies the
ordinary work. Localization therefore makes the equality legal;
the estimate is uniform in those indices. The nonsmooth limiting
boundary profile is never inserted into a stochastic identity.

## 3. Compact transport and observation heat

The weight has no position dependence and is constant under pure
transport. Its output mass obeys the corresponding weighted
continuity equation. The same raw-X envelope calculation gives

    T_h=2 int m_h Cov_h(U,V) dot grad u_h.

The support of the conditional weighted velocity is in B_(R+1),
as is its mean. Hence the pressure quadratic form is at most
4(R+1)^2 R_h. The Gaussian covariance-a derivative has heat
generator Delta/2, so its exact risk derivative is
int m_h |grad u_h|^2. This verifies the factor four in CVW12.
No global velocity moment is required for these compact-weight
transport identities. The physical Gaussian schedule still has
the exact term +a'F_h in the forward risk derivative.

For completeness, the weighted mass is positive on an ordinary
genuine product continuation: Dynkin and Lh>=-C h give
E h(V_t)>=exp(-C(t-S)) E h(V_S). The same is true in each immutable
color. Thus the strictly positive Student observation has a
well-defined posterior. This observation does not replace the
separate coarse-face or source calculation.

## 4. Faces and literal source

Projection contraction holds in the unnormalized h-weighted
measure. Since h<=1, its optimized risk is at most the unweighted
raw-X risk. Testing the latter with the h-weighted posterior,
which remains in [0,1], gives

    0<=r_X(I)-R_h(I)<=E(1-h).

The moment-tail consequence of CVW3 is valid for every k<=2:
min(|v|^2/R^2,1)<=|v|^k/R^k. The order of choices R then n is
explicit; an unproved focal or shrinking-width coarse face is
not substituted.

At a genuine source the weight is applied to the RECEIVER:
hB=mu_(I,X) tensor(h eta). Its mass factor c_h is fixed and its
immutable-bit posterior is exactly the parent's raw-X posterior.
The current-predictor squared-loss identity gives the source
difference minus the nonnegative refit square in CVW16. The
incoming prior is hB, not Pi(h nu), and the actual reset was
already included in the physical current once.

## Outcome

The compact universal weight, full receiver-weighted current,
ordinary-work payment, linear localized pressure, and source
identities are supported. They do not sign the old-parent renewal
comparison or reverse the Gaussian noise direction needed by a
coarse-to-fine argument. No spatial communication or exact target
resolution follows from this localization alone.

Fixed project deadline: 2026-11-17 05:39:07 UTC.

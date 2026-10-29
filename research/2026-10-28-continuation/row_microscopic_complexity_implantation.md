# Microscopic radial complexity is invisible to classical generators

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete auxiliary candidate; separate audit requested. This is
an obstruction to a uniform PRELIMIT raw-control budget, not a target
counterexample and not an obstruction for the exact limiting sharp law.

## MCI1. Local modification lemma

Put sigma=2s in (0,2), nu(dw)=|w|^(-d-sigma)dw, and
dmu_log=|w|^(-d)dw. Let k be any Borel, increment-even multiplier in
[lambda,Lambda]. Let f be a bounded phase-classical function with
finite velocity Hessian bound H on the velocity r-neighborhood of a
specified equation region, where 0<r<1. Replace k arbitrarily by another
even multiplier in the same interval on any measurable subset of |w|<r,
and retain it elsewhere. Then throughout that region

    |(L_new-L_old)f| <= C(d,sigma)(Lambda-lambda) H r^(2-sigma). (MCI1.1)

Indeed evenness writes the difference as one half the centered second
velocity difference integrated against (k_new-k_old)nu. The difference
has magnitude at most H|w|^2, and its integral is bounded by
omega H r^(2-sigma)/(2-sigma). The bound is independent of the number
of radial cells and the logarithmic length of the modified annulus.
No base derivatives of k are required.

Thus the function, its anchors, its modulus and every pointwise contact
relation stay EXACTLY unchanged. Only the equation source changes by
the displayed amount. The radius r may be chosen after the individual
Hessian H; no uniform bound on H is being asserted.

## MCI2. Implantation with an actual-law lower bound

For this nontrivial complexity construction assume 0<lambda<Lambda.
MCI1 itself also allows equality, but then the divergence below is absent.
Suppose the initial velocity law has a first-coordinate marginal with
density at least q_*>0 on a fixed interval [v_c-a,v_c+a]. Initial positions may
be arbitrary and may carry an initial tag. Set a0=(lambda+Lambda)/2,
c=(Lambda-lambda)/2, m=2N for a power of two N, and ell=2a/m.
Partition [v_c-a,v_c+a] into m equal half-open velocity intervals I_i. The
initial middle half of each row has mass at least p_*/m, p_*=q_*a.

Choose ANY L>0 and 0<r<1. Partition [log r-L,log r) into m equal
logarithmic radial cells J_j. On the corresponding annulus set

    k_new(t,x,v,w)=a0+c S_ij whenever v1 in I_i,
                  log|w| in J_j,                    (MCI2.1)

where S=[[H_N,-H_N],[-H_N,H_N]] is HCO's balanced Hadamard matrix.
Outside these rows retain k; outside the annulus retain k. Finally set
k_new=lambda below eta, with 0<eta<r exp(-L). This last modification
also lies below r, so MCI1.1 still bounds the TOTAL generator change.

Construct the actual conservative kinetic law by TBI: independent
additive lambda noise below eta and finite Lambda proposals above eta,
accepted with probability k_new/Lambda. It has the exact coefficient,
zero symmetric velocity drift, no continuous velocity martingale and
X'=V (or X'=-V). It has phase densities at every positive deterministic
time. If the initial phase law has a finite beta moment, the usual
beta-moment estimates, for beta<min(1,sigma), depend only on that initial
moment and the stable parameters, independently of r,L,eta,N. No moment
claim is made for an arbitrary initial position law with infinite moment.

For every 0<ell<=1, the conditional stable maximal estimate gives

    P(sup_(t<=tau)|V_t-V0|>ell/8 | F0)
                                      <= C tau ell^(-sigma). (MCI2.2)

For completeness, split proposals/jumps at a fixed small multiple of
ell. The conditional probability of any larger jump is at most
C tau ell^(-sigma). Doob's conditional L2 inequality for the remaining
compensated martingale gives the same bound, since its variance is at
most C tau ell^(2-sigma). Evenness removes annular drift. Multiplying
each compensated identity by an arbitrary F0-event proves the conditional
claim without independence of future controls.

Choose tau_N=theta ell^sigma, with structural theta small enough that
the right side of MCI2.2 is at most 1/4. A trajectory starting in the
middle half of I_i then stays in I_i with probability at least 3/4.
Consequently, for EVERY deterministic 0<t<tau_N,

    P(V_t^1 in I_i)>=beta0/m, beta0=3p_*/4.          (MCI2.3)

Consider any decomposition along this actual law

    e_t(w)=k_new(t,Z_t,w)-A_t(theta_w)-d(t,w)
                                     -<b_t,C(t,w)>_H,

where A is bounded and jointly predictable/measurable, d is bounded
deterministic jointly measurable, H is any real separable Hilbert space,
b is strongly predictable, C is deterministic strongly jointly measurable,
and ||b||<=M_b, ||C||<=M_C, R=M_b M_C. The bounds on A,d are not charged.
The factors may depend on N,L,r and the entire actual past.

Condition on the ACTUAL current row {V_t^1 in I_i}, then average over
each radial cell and the sphere. Exactly the DHO5 computation gives

    D_t:=E integral_(r exp(-L)<|w|<r)|e_t(w)|^2 dmu_log
            >= beta0 omega L (c-R/sqrt(N))_+^2       (MCI2.4)

for almost every t in (0,tau_N). To recall its normalization, conditional
Bochner averaging gives a matrix identity
a0+cS_ij=A_i+d_j+<b_i,C_j>+E_ij, with
||E||_F^2<=m^2 D_t/(beta0 omega L). Pairing with S kills row and column
terms; ||S||_op=2sqrt(N), ||S||_F=m and ||(<b_i,C_j>)||_*<=mR give
c<=R/sqrt(N)+sqrt(D_t/(beta0 omega L)). Thus

    E integral_0^(tau_N) integral_(annulus)|e_t|^2 dmu_log dt
          >= beta0 omega tau_N L(c-R/sqrt(N))_+^2.  (MCI2.5)

The upper radius r may be arbitrarily small without affecting this
lower bound. Choose N_j to infinity and L_j=j/tau_(N_j). For EVERY
fixed finite R the lower bound then tends to infinity, while r_j can
be chosen independently to make the generator change smaller than 1/j.

## MCI3. Conditional application to original sharp classical profiles

If a sharp-failure sequence exists, retain the original classical
functions used by ROR rather than only their viscosity limit. Apply
MCI1--2 to each growing compact extension W_j in ROR2. Use its finite
individual Hessian bound to choose r_j tending to zero so that the
additional source is at most 1/j throughout its stopping region; choose
eta_j below r_j exp(-L_j). The DSC receiving-velocity distribution is
fixed on a nondegenerate compact annulus. Its first-coordinate marginal
is bounded below on some fixed nonempty interval (also for d=1), so
MCI2 applies. The two tagged initial positions need not have densities.
The interval need not be centered at zero; for d=1 choose one subinterval
of either receiving-annulus component.

The lower bound may moreover be charged BEFORE ROR's stopping time.
The initial phase law is in one fixed compact. On the row-retention event
of MCI2.2, the full velocity stays within ell/8 of its initial value;
thus it stays in a fixed velocity compact, and position displacement is
at most tau_N times a fixed velocity bound. Decrease theta if necessary.
For all sufficiently large ROR boxes, their fixed positive margin around
the initial compact then implies no exit before tau_N on that event.
Hence P(V_t^1 in I_i,t<tau_ROR)>=beta0/m throughout that interval.
Repeat the conditional row calculation on these alive row events: the
same MCI2.5 lower bound holds with its expected error restricted to
t<tau_ROR. The obstructing cost is therefore within the controlled
classical region, not hidden in an uncontrolled post-exit part of the law.

These modifications leave W_j and its initial contact/near-binary
deficit unchanged. They retain the stable characteristic bounds and
moment estimates. Thus ROR's stopped martingale residual still tends
to zero, and its overshoot uniform integrability still holds. Joint
actual-path/control subsequences realize the SAME sharp continuous
profile u as a martingale; STE and the initial near-binary law give
the same O(alpha) limiting color bracket and clipped BV source bounds.
No uniqueness or equality with the old path law is asserted.

Nevertheless, the new PRELIMIT actual controls have arbitrarily large
raw approximation costs MCI2.5 at every fixed Hilbert complexity R.
This excludes deducing a uniform prelimit whole-small-increment
square-Dini factor budget merely from this classical source/contact,
stable-moment and near-binary realization package. At finite j the
martingale statements are stopped and have a vanishing residual; this
paragraph does not silently assert exact LSP hypotheses for W_j.

## MCI4. Why this does not obstruct a limiting or scale-selected route

For every fixed increment annulus, the implants are eventually absent.
With m(dw)=(1 wedge |w|^2)nu(dw), the total control perturbation obeys

    integral |k_new-k_old| dm <= C r_j^(2-sigma) ->0,

uniformly at every base. For every smooth compact test phi, its generator
perturbation tends uniformly to zero by MCI1.1. Hence the inserted
critical logarithmic complexity is invisible to the relaxed-control
topology used in ROR/MRP. It need not remain in any exact limiting law.

There is therefore NO conclusion that an exact sharp-failure law must
have infinite approximation cost. A finite budget obtained after the
actual limit, a scale-selected budget, or a direct posterior commutator
criterion remains possible. The proved obstruction is specifically to
uniform raw PRELIMIT budgets. It produces no counterexample to the
authoritative Holder problem.

Dependencies: HCO3 (balanced matrix algebra); DHO4--5 (actual conditional
row averaging); TBI (explicit law and positive-age density); ROR2--6
(original-classical realization); DSC3 (common receiving-velocity law).

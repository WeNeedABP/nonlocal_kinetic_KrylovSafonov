# Exact likelihood cost and the paid ballistic transfer of the pure cohort

Date: 2026-11-03. Author: /root/copy_current.
Status: auxiliary transfer theorem and a precise remaining gate;
independent audit requested. No fixed-volume Borel hitting theorem or
original sharp-family contraction is asserted.

## CBT1. One fixed actual law and its pure-cohort tilt

Use PCT with its RESTARTED age on [s,T], T=s+ell h, c=1/h, and
M=lambda_A(e^ell-1). The actual original source count N has constant
rate lambda_A. Put

    S=sum_(source r in (s,T)) exp[(r-s)/h],
    dQ_h/dP=cS/M,
    m=lambda_A ell h.

PCT supplies this honest positive path law, its exact terminal recent
marginal, and its one distinguished source with the ORIGINAL postfuture.
All statements below use that actual law; no responding row is frozen.
The source-count calculations concern the complete original marked
history. They do not identify its information with ordinary phase
information.

## CBT2. The path likelihood has a sharp logarithmic entropy cost

Under P, N=N_T-N_s is Poisson(m). Conditional on N=n its event times
are n independent uniforms on the slab, so

    E_P[S | N=n]=n(e^ell-1)/ell.

It follows exactly that

    E_Q f(N)=E_P[N f(N)]/m,
    N under Q has law 1+Poisson(m).                    (CBT1)

Since N<=S<=e^ell N and N>=1 under Q,

    log c-log M
       <= D(Q_h||P)
       =log c-log M+E_Q log S
       <=log c-log M+ell+log(1+m).                     (CBT2)

Thus the path relative entropy is log(1/h)+O(1), not O(1). For
c>=M the likelihood is at least one on {N>=1} and zero on {N=0};
with total variation defined as sup_A |Q(A)-P(A)|,

    ||Q_h-P||_TV=P(N=0)=exp(-m).                      (CBT3)

For every fixed p>1, the original-P p-th moment of this likelihood
is comparable to h^(1-p) for sufficiently small h. This follows
either from N<=S<=e^ell N and the Poisson moment estimate E N^p~m,
or by isolating N=1 for the lower bound. The constants depend on the
fixed source, ell and p, not on the responding row.

These statements do not preclude ordinary phase contraction: forgetting
the source history can strictly reduce relative entropy. They show why
a path-law equivalence assertion alone cannot supply that contraction.

## CBT3. What an original fidelity budget transfers, and its sharp cost

For any terminal test 0<=R<=1 with E_P R<=epsilon,

    E_Q R <=(c e^ell/M) E_P[N R]
           <=(c e^ell/M)[epsilon+m-1+exp(-m)]
           <=C epsilon/h+C h.                         (CBT4)

The middle line uses N R<=R+(N-1)_+; the last uses
m-1+exp(-m)<=m^2/2. This elementary bound is useful, for example,
when h is a positive power of epsilon smaller than one. The additive
O(h) term is not claimed optimal for every joint regime.

If R_t is a bounded nonnegative P-submartingale, the same estimate
controls its value at the distinguished birth. Indeed, optional
conditioning at each ORIGINAL source gives

    E_P sum kappa_tau R_tau
       <=E_P sum kappa_tau R_T.

This keeps its actual post-source value and original continuation.

The factor 1/h cannot be removed using only this fidelity premise,
even when epsilon is much smaller than h. Choose a deterministic
subinterval A inside (s,T) of length epsilon/lambda_A, and let
R_t=1_{N(A intersect(s,t])>=1}. Then R_t is an actual bounded
submartingale, E_P R_T=1-exp(-epsilon)~epsilon, whereas

    E_Q R_T >=Q(tau_* in A)>=c_ell epsilon/h.          (CBT5)

This is a calibration using the actual Poisson source, not an alleged
kinetic solution or a realization of the sharp PDE profile. It proves
the limitation of a transfer argument which uses only the original
mean error and source chronology. Extra profile structure could improve
it and would have to be used explicitly.

## CBT4. A genuine uniform ballistic coupling on the short slab

For this section start the original continuation at a deterministic
phase (x_0,v_0) at time s, with any retained admissible history. The
construction itself does not require an atomless left endpoint; any
use of a buffered Minty theorem retains its own nonatomic hypotheses.
Allow d velocity coordinates and one active position coordinate.

In PCT's chronological representation draw the distinguished scaled
time R=(tau_*-s)/h and mark W. Their laws are

    P(R in dr)=e^r dr/(e^ell-1),       0<r<ell,
    Law(W)=q_A(w)dw=j_A(w)nu(dw)/lambda_A.

Couple the actual Q path with the ballistic reference using the SAME
initial phase, R and W. In the Galilean and h-spatial coordinates put

    Y_theta=(X_(s+h theta)-x_0-h theta (v_0)_1)/h,
    Z_theta=V_(s+h theta)-v_0,
    Y_theta^0=(theta-R)_+ W_1,
    Z_theta^0=1_(theta>=R) W.

The original stable upper row gives the usual conditional maximal tail
C h delta^(-sigma), both before the distinguished source and after
its actual postphase. The latter future is ORIGINAL by PCT3. Taking
the union of these two errors gives, for 0<delta<=1,

    Q(sup_(theta<=ell)(|Y_theta-Y_theta^0|
                       +|Z_theta-Z_theta^0|)>C_ell delta)
                    <=min(1,C h delta^(-sigma)).       (CBT6)

Indeed the velocity difference from the corresponding constant velocity
is bounded by the pre- and post-source martingale increments; integrating
over the h slab and dividing the position error by h introduces only
the fixed factor ell. The real mark W is retained, including its sign.
All other original jumps remain in those maximal increments.

Consequently bounded Lipschitz tests of the scaled path, or any fixed
scaled endpoint, have uniform error at most C omega_sigma(h), where

    omega_sigma(h)=h                  if 0<sigma<1,
                    h log(e/h)        if sigma=1,
                    h^(1/sigma)       if 1<sigma<2.     (CBT7)

This follows by integrating min(1,C h delta^(-sigma)) over delta in
(0,1). It is an actual-law statement uniform over the allowed feedback
rows, not a regularity assertion for their transition densities.

## CBT5. The explicit limiting endpoint density and its exact test class

At scaled time 0<theta<=ell, the ballistic law has an unborn atom at
(0,0) of mass (e^ell-e^theta)/(e^ell-1), and a born part with density

    p_theta(y,w)
      =q_A(w) e^(theta-y/w_1)
           /[(e^ell-1)|w_1|]
         1_(0<y/w_1<theta),             w_1!=0.        (CBT8)

The formula follows from y=(theta-r)w_1 and dr=|w_1|^(-1)dy.
The hyperplane w_1=0 has zero mark measure. At theta=ell all mass is
in this born density. For a source chosen with a positive density on
an annular open block, CBT8 is bounded below on each compact subblock
with w_1 separated from zero and 0<y/w_1<theta.

For every Borel endpoint set A, the coupling gives the precise bound

    Q((Y_theta,Z_theta) in A)
       >=P((Y_theta^0,Z_theta^0) in A^(-C_ell delta))
                                  -C h delta^(-sigma), (CBT9)

where A^(-r)={z:dist(z,A^c)>r}. In particular any FIXED open block of
positive ballistic mass is reached with a positive lower limit. Fixed
bounded Lipschitz tests have the rate CBT7.

Neither conclusion is a lower bound for EVERY positive-volume Borel
set of a given volume, uniformly in an h-dependent set. Eroded sets can
be empty even at positive volume. No total-variation minorization of
the actual endpoint law by CBT8 follows from CBT6. This is the exact
set-stability obligation in using the ballistic coupling for a
Krylov--Safonov contraction.

## CBT6. The sharp-profile use still needs another paid interface

Even supposing a favorable matching of two ballistic endpoint priors,
a simple sharp-profile comparison has two separate costs. If two
actual endpoints with labels 0 and 1 are coupled within kinetic
distance delta on an event of probability theta_0, and the ORIGINAL
profile has seminorm at most one and exponent alpha, then

    theta_0(1-delta^alpha)
       <=E_Q min(1,|U(Z^0)-0|)
          +E_Q min(1,|U(Z^1)-1|)+bad_coupling_mass.     (CBT10)

This is the triangle inequality on the coupled event: if either error
exceeds one, its clipped value already pays 1-delta^alpha; otherwise
clipping does not change either error. Here 0<delta<=1. It assumes no
common projected row. Original mean CLIPPED fidelity O(alpha),
transferred only through CBT4, gives a cost O(alpha/h+h). An untruncated
original L1 bound implies this clipped premise, but no untruncated
Q error bound or unpaid profile-tail removal is inferred. If delta=h^q with
q>0 and alpha log(1/h) small, the separation gain on the left is only
of order alpha log(1/h). The ratio of the former coefficient to the
latter is 1/[h log(1/h)], which diverges as h decreases. Thus these
two proved estimates do not by themselves yield a small-scale
contradiction, even before paying the additional O(h) term or the
bad-coupling probability.

This is a limitation of that particular quantitative inference, not
a lower bound on the actual sharp-profile error. A closing use of
PCT would need a stronger source-sensitive fidelity estimate, a true
Borel endpoint/occupation comparison, or a signed own-chart work
estimate which avoids this loss. The honest cohort law and its
positive ballistic limiting density do not supply any of those
additional steps automatically.

## Sources and scope

- PCT: `copy_terminal_pure_source_cohort_tilt.md`, frozen
  `c4ff309bfaa6d8bd0b2c2a5eec16389641ecf65c`, supplies the exact actual
  tilt and distinguished original future. Its independent receipt is
  `entropy_audit_terminal_pure_source_cohort.md`,
  `cc5781562df848da8e017289e790999532b3bf17`.
- The conditional stable maximal tail is the original upper-row split
  and martingale estimate used in VCW/WCT; no additive heat kernel is
  being assigned to a state-dependent row.
- CVR/SSC/RSP, recorded explicitly in PCT7, already separate actual
  source continuations, weak receiving tests, and the stronger Borel
  graph/current transfer. CBT9--10 retain the same distinction.

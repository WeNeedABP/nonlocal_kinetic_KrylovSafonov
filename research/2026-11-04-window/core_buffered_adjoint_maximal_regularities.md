# Full buffered adjoint regularity and an actual critical-pairing defect

Date: 2026-11-04. Author: /root/core_response.
Status: auxiliary proof candidate; independent audit requested.
Abbreviation: BAM.

The Fourier-characteristic Schur argument was suggested independently by
/root/core_challenge; it is reconstructed completely below. It proves full
velocity-order L2 regularity for the NEW constant-baseline, finite-coarse
forward density away from its initial time. It also gives the kinetic
spatial order and the transport derivative. Constants are independent of
the rough coarse feedback and of the native exponent alpha.

This stronger density norm still does not force the critical pairing
against an alpha->0 field to converge. Section 6 constructs an ACTUAL
smooth-selector finite-core law exhibiting that defect. The example has
uniform C^alpha control and a fixed time buffer, but fails the native
small-source and opposite-anchor package, which is stated explicitly.
It does not refute the target. Its role is to isolate what the original
equation must still eliminate.

## BAM1. The constant-baseline equation

Use the full finite-core actual law of NBC/CSL, before source killing,
with generator

    v dot grad_x + l L_0 + B_t,

where L_0 has Fourier symbol -kappa_(d,sigma)|eta|^sigma and B is the
finite coarse jump operator. Write c=l kappa_(d,sigma)>0 and let
M be a uniform potential rate. The density satisfies

    partial_t p+v dot grad_x p+c|D_v|^sigma p=F,
    F=B_t^*p.                                         (BAM1)

The adjoint finite-rate operator is bounded on both L1 and L-infinity
with norm at most 2M. Its gain kernel has both incoming and outgoing
integrals at most M, so Schur's inequality also gives

    ||B_t^*f||_L2<=2M||f||_L2.                         (BAM2)

No derivative of its measurable feedback is taken.

The additive kinetic density satisfies
||G_t||_infinity<=C t^(-kappa), kappa=d(1+2/sigma).
This follows either from NBC's two-selected-smooth-mark construction
(the same exponentially small failure probabilities dominate the
density sup norms) and scaling, or from its sufficiently high L1
derivative bounds.

The bounded-perturbation Duhamel series gives a global density bound
from ANY initial probability measure:

    ||p_t||_infinity<=C t^(-kappa)exp(4Mt).             (BAM3)

To verify the singular initial interface, in a term with n coarse
operators the n+1 additive intervals sum to t; one has length at
least t/(n+1). Apply L1-to-L-infinity smoothing only on that interval,
L1 bounds before it and L-infinity bounds after it. The term's
simplex-integrated bound is

    C t^(-kappa)(n+1)^kappa (2Mt)^n/n!.

Since (n+1)^kappa<=C_kappa 2^n, summation proves (BAM3).
The actual probability law has mass one. On every fixed positive-time
buffer [delta/2,T], it is therefore uniformly bounded in L2 as well.

## BAM2. Two elementary affine-frequency estimates

For every E,B in R^d and sigma>0,

    int_0^1 |E+uB|^sigma du >=c_sigma |E|^sigma,
    int_0^1 |E+uB|^sigma du >=c_sigma |B|^sigma.        (BAM4)

For the first inequality, if |B|<=2|E|, integrate over u in [0,1/4],
where the norm is at least |E|/2. If |B|>2|E|, integrate over
u in [3/4,1], where it is again at least |E|/2.
For the second, at least one endpoint has norm at least |B|/2.
Apply the first inequality at that endpoint, reversing the segment
when necessary.

Let a(t)=c|eta_0-t xi|^sigma. The two consequences are

    int_s^t a(u)du >=c_1(t-s)a(t),
    int_s^t a(u)du >=c_2 |xi|^sigma(t-s)^(1+sigma).     (BAM5)

The constants depend only on c and sigma as appropriate. These bounds
include a frequency characteristic crossing zero.

## BAM3. L2 maximal regularity with zero initial value

For a zero-initial-value solution of (BAM1) with F in L2, Fourier
transformation in (x,v) gives

    partial_t p_hat-xi dot grad_eta p_hat
                                  +c|eta|^sigma p_hat=F_hat.

Along eta(t)=eta_0-t xi this is

    q'(t)+a(t)q(t)=f(t),
    q(t)=int_0^t exp[-int_s^t a(u)du] f(s)ds.          (BAM6)

At each time the change eta<->eta_0 is a translation, hence unitary
in the full Fourier measure dxi deta.

For the velocity derivative consider
K(t,s)=a(t)exp[-int_s^t a]1_(s<t).
Its column integral is at most one, because it is the derivative
of 1-exp[-int_s^t a]. Its row integral is at most 1/c_1 by the first
bound in (BAM5):

    int_0^t a(t)exp[-int_s^t a]ds
       <=a(t)int_0^infinity exp[-c_1 h a(t)]dh<=1/c_1.

At a(t)=0 the row is zero. Schur's L2 inequality, followed by
Plancherel in the characteristic frequencies, proves

    || |D_v|^sigma p ||_L2(dt dx dv) <=C||F||_L2.      (BAM7)

For the spatial derivative set b=|xi|^(sigma/(1+sigma)).
The second bound in (BAM5) bounds its kernel by

    b exp[-c_2(b(t-s))^(1+sigma)]1_(s<t).

Both row and column integrals of this majorant are structural
constants. Therefore

    || |D_x|^(sigma/(1+sigma)) p ||_L2 <=C||F||_L2.    (BAM8)

Finally (BAM1) gives
|| (partial_t+v dot grad_x)p ||_L2<=C||F||_L2.
These proofs apply first to smooth compact data and then by the
explicit Fourier formula and L2 density. They invoke no spatial
regularity of B.

## BAM4. Actual positive-time density bounds and a strong-forcing criterion

Take a smooth time cutoff chi equal to zero before delta/2 and one
after delta, with |chi'|<=C/delta. The zero-initial field chi p has
constant-baseline source

    chi B_t^*p+chi' p.

By (BAM2--3) this lies in L2. Equations (BAM7--8) yield

    || |D_v|^sigma p ||_L2([delta,T])
    +|| |D_x|^(sigma/(1+sigma))p ||_L2([delta,T])
    +|| (partial_t+v dot grad_x)p ||_L2([delta,T])
         <=C(M+delta^(-1))||p||_L2([delta/2,T])
         <=C_(r,delta,T).                             (BAM9)

The core multiplier has magnitude at most C|eta|^sigma, so the same
bound holds for L_(<=r)p. Tagwise densities satisfy these estimates
separately; their masses can be carried through every bound.

Consequently the baseline core pairing on a compact phase region of
this positive-time strip is bounded independently of alpha whenever
the test field is uniformly bounded there. This improves NBC's
whole-horizon 1/alpha certificate on such a strip, but is not smallness.

There is a useful precise compactness criterion. Suppose p_n->p and
F_n=B_n^*p_n->F strongly in L2 on [delta/2,T] (with a slightly earlier
buffer if needed). The time-cutoff sources then converge strongly.
The same constant-baseline estimates applied to their differences give

    |D_v|^sigma p_n -> |D_v|^sigma p
                      strongly in L2([delta,T]),       (BAM10)

and similarly for the spatial and transport orders. The critical
pairing then passes against a merely weak-L2 convergent bounded
field. Strong convergence of the coarse adjoint forcing is a
SPECIFIC sufficient condition; weak compactness of the forcing
does not suffice.

For CSL at fixed alpha, local uniform field convergence gives
b_n(t,z,w)->b(t,z,w) at every fixed finite source/mark point.
Its entire-path TV convergence and (BAM3) imply p_n->p strongly
in L2 on a positive-time buffer. Then
B_n^*(p_n-p) tends to zero by (BAM2). For the remaining gain term,
Cauchy--Schwarz in the finite coarse mark measure gives

    ||int (b_n(z-(0,w),w)-b(z-(0,w),w))
                       p(z-(0,w))nu(dw)||_L2^2
      <=nu{|w|>r} int p(z)^2
                       int |b_n(z,w)-b(z,w)|^2nu(dw) dz dt.

Dominated convergence proves its vanishing; the loss term is even
simpler. This verifies the strong-forcing premise directly.
Across alpha->0, the coarse selectors may carry a Young measure,
and that premise has not been proved.

## BAM5. The initial strip has a different quantitative cost

NBC's output-block estimate can retain the actual horizon delta:

    int_0^delta ||Delta_j^v S_t mu||_1dt
                  <=C min(delta,2^(-sigma j))||mu||.

Applying the same mild-source argument and the native velocity
Holder bound, for delta<=r^sigma and 0<alpha<min(sigma,2-sigma,1),

    |int_0^delta <p^D_t,L_(<=r)F(t)>dt|
       <=C H A_delta delta^(alpha/sigma)
                     [1/alpha+1/(sigma-alpha)+1/(2-alpha)], (BAM11)

where
A_delta=mass_initial+int_0^delta||B_t^*p^D_t||_TVdt
                         +mass_exit_on_[0,delta].
All true exits remain charged by their post-exit measure.

To check the exponents, split the velocity blocks at r^(-1) and
delta^(-1/sigma). Below r^(-1) use
delta r^(2-sigma)2^((2-alpha)j); between these thresholds use
delta 2^((sigma-alpha)j); above the latter use 2^(-alpha j).
The three geometric sums give (BAM11).

It tends to zero as delta->0 for every FIXED alpha, uniformly in the
native approximation index. It gives no uniform alpha->0 removal
of the initial fibre layer. Thus the positive-time density estimate
does not silently dispose of a singular initial tag trace.

## BAM6. An actual smooth-selector law with a nonzero critical defect

This calibration is in d=1 and uses velocity modulo 2pi. It lifts to
a genuine process on R_v started uniformly on [0,2pi], together
with X'=V; the tested fields are independent of x. Normalize torus
Lebesgue measure to one.

Fix r, eta, l=lambda/2, and the CSL ellipticity constants. For integer
N->infinity set

    F_N(v)=1/2+A cos(Nv),       0<A<=1/(4e),
    alpha_N=1/log N.

For sufficiently large N,

    0<=F_N<=1,
    [F_N]_C^(alpha_N)<=2^(1-alpha_N)A N^(alpha_N)<=1.

The fields are globally smooth, time independent, and extend over
every fixed future buffer. Build the ACTUAL one-tag I=0 CSL row:

    a_N=l on |w|<=r,
    a_N=m-(Lambda/2)tanh(delta_w^2 F_N/eta) on |w|>r.

Thus its coarse perturbation of l L_0 is

    b_N(v,w)=(Lambda/2)[1-tanh(delta_w^2F_N(v)/eta)]
                         1_(|w|>r),                   (BAM12)

with rate bounded by M=Lambda nu{|w|>r}. Start its velocity modulo
2pi from the uniform law. Let p_N(t,v) be its actual torus density.

The coefficients and density are 2pi/N-periodic. On the mean-zero
subspace of that period, the additive stable semigroup contracts
L2 by exp(-c N^sigma t). Writing q_N=p_N-1, the mild equation gives

    sup_(t<=T)||q_N(t)||_2
       <=[2M/(c N^sigma)](1+sup_(t<=T)||q_N(t)||_2).

For large N, therefore,

    sup_(t<=T)||p_N(t)-1||_2<=C_r N^(-sigma).           (BAM13)

This is strong convergence of the actual marginal densities, not
merely formal solutions of a chosen forward equation.

For any fixed 0<delta<T, use the actual forward equation and pair
with the time-independent F_N:

    int_delta^T <F_N,lL_(<=r)p_N>dt
       =<F_N,p_N(T)-p_N(delta)>
        -int_delta^T <B_N F_N,p_N>dt
        -int_delta^T <lL_(>r)F_N,p_N>dt.               (BAM14)

The first term is O(N^(-sigma)). The last has zero uniform-density
mean and is also O(N^(-sigma)), since its operator is finite-rate.
Replacing p_N by one in the middle term has the same error.

Since the row is increment even,

    int B_N F_N dv
       =-(Lambda/4)int_(|w|>r)int_Torus
           d_N(v,w)tanh(d_N(v,w)/eta)dv nu(dw),

    d_N(v,w)=2A cos(Nv)[cos(Nw)-1].                    (BAM15)

The linear d_N term integrates to zero. The displayed remaining
integrand is nonnegative and has a uniformly positive mean:
restrict to cos(Nv)>=1/2 and w in [r,2r] with cos(Nw)<=0.
For Nr sufficiently large these sets have fixed positive velocity
fraction and mark mass at least c r^(-sigma), respectively.
There |d_N|>=A.

Equations (BAM14--15) consequently give

    liminf_N int_delta^T <F_N,lL_(<=r)p_N>dt
       >=c (T-delta)Lambda r^(-sigma)
                                      A tanh(A/eta)>0. (BAM16)

Meanwhile p_N->1 strongly and F_N converges weak-star to 1/2.
The baseline-core pairing of those two limits is zero.
This is an actual noncompact critical pairing despite the full
positive-time adjoint bounds, uniform native-type C^alpha control,
and a fixed future buffer.

One can identify the positive limit exactly by periodic averaging
of the integrable coarse mark density: replace cos(Nv),cos(Nw)
by two independent Haar angles in (BAM15), then multiply by
nu{|w|>r}. The lower bound (BAM16) already proves the needed
nonzero-defect assertion.

## BAM7. Why the calibration is NOT a native counterexample

The missing original equation is decisive. At every velocity with
cos(Nv)=1, all paired second differences of F_N are nonpositive, and
for ANY admissible original row lambda<=k<=Lambda,

    L_k F_N(v)
       <=-lambda A int(1-cos(Nw))nu(dw)
       =-lambda A kappa_sigma N^sigma.                (BAM17)

Since T F_N=0, no such row can give a source tending to zero.
The example also does not carry the normalized opposite anchors
and nearly pure initial receiving law. It is therefore NOT an
example satisfying all NCI premises and NOT a target refutation.

What it rules out is the proposed ANALYTIC shortcut:
full density maximal regularity, strong density compactness,
bounded range, exponent-alpha modulus and a future buffer do not
alone force critical adjoint products to converge as alpha->0.
The original native dynamics must eliminate an actual defect,
not just supply an unused background hypothesis.

For a single constant original row, evolving a high-frequency
terminal wave backward from time T+b multiplies its amplitude on
[0,T] by at most exp(-c b N^sigma). That familiar buffered damping
eliminates this calibration. No corresponding arbitrary measurable
kinetic-row damping estimate is supplied here.

## Remaining task and inspected inputs

BAM9 gives the promised buffered density norm. BAM10 states a
specific sufficient strong-forcing condition. BAM16 shows why
density regularity by itself cannot remove the alpha-zero
microdefect. BAM11 keeps the initial trace loss separate.

NBC, core_native_adjoint_baseline_compactness.md, supplies the
self-contained additive kernel bounds, exact killed balance and
native source localization. CSL supplies the literal tanh selector.
The original-law/native source remains the load-bearing extra
input needed to estimate the signed J functional. No estimate
making that J vanish has been proved in this note.

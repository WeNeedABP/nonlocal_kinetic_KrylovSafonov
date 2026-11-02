# The residual no-compression threshold is sharp for actual classical solutions

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: written proof, self-checked; independent review requested.
This is an obstruction to extending RNC below stable order one, not a
counterexample to the target Holder estimate.

## SRS1. Statement

Write sigma=2s. Fix 0<sigma<1, d=1 and the constant even kernel
K(w)=kappa |w|^(-1-sigma), with kappa>0. There exist bounded smooth,
x- and t-independent classical solutions f_epsilon of the exact target
equation, with uniformly bounded forcing h_epsilon and uniformly bounded
Lipschitz norms, for which the quadratic logarithmic envelopes

    g_epsilon(c)=sup_v {-log f_epsilon(v)-B(v-c)^2}

have unique maximizing velocities on a fixed center interval [-d0,d0]
whose whole image has diameter O(epsilon). At c=0 the actual QLE
receiving residual for the globally valid upper test phi=0 has energy
bounded uniformly in epsilon. Thus source payment, bounded height,
the exact common-envelope relation and classical admissibility do not
extend the RNC fixed-center no-compression conclusion to sigma<1.

The same family has residual energy of exact logarithmic order when
sigma=1 and exact power order epsilon^(1-sigma) when 1<sigma<2.
Those orders agree with RNC's inverse bounds.

## SRS2. Explicit smooth family

Fix r>0 and choose a smooth nondecreasing cap chi:[0,infinity)->[0,2r]
such that chi(z)=z for 0<=z<=r, chi(z)=2r for z>=3r, and
0<=chi'<=1. Such a cap follows by integrating a smooth derivative
equal to one on [0,r], zero after 3r, and with integral r on [r,3r].
Fix B,A,d0>0 with

    2B d0<A,                 B d0^2<A r/2.                    (SRS2.1)

For example r=1/2, B=1, A=4, d0=1/4 satisfy these inequalities.
For 0<epsilon<r/2, put

    q_epsilon(v)=chi(sqrt(v^2+epsilon^2)-epsilon),
    U_epsilon(v)=exp(A q_epsilon(v)),
    F_epsilon(v)=-A q_epsilon(v).

These functions are smooth and even, 1<=U_epsilon<=exp(2Ar), and
|U_epsilon'|<=A exp(2Ar), independently of epsilon. Set f_epsilon=U_epsilon
on D and h_epsilon=-L_K U_epsilon on Q. Since T f_epsilon=0, this is
an actual classical solution of the target equation. In QLE notation
one may take u_epsilon=U_epsilon-1/2>=0 and delta=1/2, so U=u+delta
is exactly U_epsilon; this is not an arbitrary surrogate potential.

The uniform first difference estimate gives, for sigma<1,

    |h_epsilon(v)|
      <=2kappa A exp(2Ar)/(1-sigma)
          +4kappa exp(2Ar)/sigma.                             (SRS2.2)

Indeed split the integral at |w|=1, using the uniform Lipschitz bound
inside and twice the uniform supremum outside. The principal value is
in fact absolutely convergent in this subcritical range. For each
epsilon the classical second derivatives additionally justify the PV
at every order sigma<2. No measurable or distributional solution
interface is being substituted.

## SRS3. A whole fixed center interval is compressed

For |c|<=d0, the trial v=0 has value -Bc^2>=-Bd0^2. If |v|>=r, then
sqrt(v^2+epsilon^2)-epsilon>=r/2 and hence q_epsilon(v)>=r/2.
By (SRS2.1), F_epsilon(v)-B(v-c)^2<-Bd0^2. Every maximizer is
therefore strictly in |v|<r, where chi is the identity because
sqrt(v^2+epsilon^2)-epsilon<=|v|<r. In this core the objective is
strictly concave. Its unique maximizer v_epsilon(c) obeys

    2B(c-v)=A v/sqrt(v^2+epsilon^2).                           (SRS3.1)

It has the sign of c and |v|<=|c|. With k=2Bd0/A<1,

    |v_epsilon(c)|/sqrt(v_epsilon(c)^2+epsilon^2)<=k,
    |v_epsilon(c)|<=k epsilon/sqrt(1-k^2).                    (SRS3.2)

The whole maximizing-velocity image of [-d0,d0] has diameter at most
2k epsilon/sqrt(1-k^2). Meanwhile the exact identity
v=c+g_epsilon'(c)/(2B) holds. This family retains the genuine common
potential relation whose absence invalidated earlier arbitrary-control
comparisons.

## SRS4. The actual residual and its precise order

At c=0, v=0 is the maximizer and g_epsilon(0)=0. Since F_epsilon<=0,
g_epsilon<=0 globally. Thus phi(c)=0 is a smooth GLOBAL upper receiving
test, not merely a local one. The QLE residual is exactly

    R_epsilon(w)=exp(F_epsilon(0)-F_epsilon(w))-1
                =exp(A q_epsilon(w))-1>=0,
    E_epsilon=2kappa integral_0^infinity R_epsilon(w)
                                             w^(-1-sigma) dw. (SRS4.1)

At this actual stationary contact QLE is an equality with the source:
the nonlinear test collision and modified transport are both zero,
and h_epsilon(0)=-E_epsilon. The normalized source is paid because
U_epsilon(0)=1. No missing transport derivative subsidizes the residual.

For 0<w<r, q_epsilon(w)=sqrt(w^2+epsilon^2)-epsilon. It is at most
w and, for 2epsilon<=w<=r, at least w/2. Consequently the energy is
uniformly bounded for sigma<1 and converges, by dominated convergence,
to the finite capped-cone energy E_0. A uniform dominator is Cw near
zero and a constant outside, multiplied by the stable measure.

At sigma=1,

    E_epsilon=2kappa A log(1/epsilon)+O(1).                  (SRS4.2)

To verify the remainder, on epsilon<=w<=r the replacement of q_epsilon
by w changes it by at most epsilon, so the exponential replacement
cost integrates to O(epsilon integral_epsilon^r w^(-2)dw)=O(1).
Replacing exp(Aw)-1 by Aw has O(w^2) error. The inner interval has
q_epsilon(w)<=w^2/(2epsilon), so its cost is O(1), and the fixed tail
has bounded cost.

For 1<sigma<2, the substitution w=epsilon y gives

    lim_(epsilon->0) epsilon^(sigma-1) E_epsilon
       =2kappa A I_sigma,
    I_sigma=integral_0^infinity (sqrt(1+y^2)-1)y^(-1-sigma)dy
       = [1/(2sigma)] Beta(1-sigma/2,(sigma-1)/2).            (SRS4.3)

The scaled integrand tends to A(sqrt(1+y^2)-1)y^(-1-sigma).
The bound exp(Aq)-1<=A exp(2Ar)q and q_epsilon(epsilon y)
<=epsilon(sqrt(1+y^2)-1) provide an integrable dominator, since
its powers at zero and infinity are y^(1-sigma) and y^(-sigma).
Integration by parts and then t=y^2 give the beta identity; both
boundary terms vanish exactly when 1<sigma<2.

## SRS5. Scope and next direct obligation

This is a genuine classical PDE calibration of the subcritical
threshold, with fixed ellipticity parameters and uniformly bounded
right-hand side for sigma<1. It does not refute any positive Holder
estimate: f_epsilon is uniformly Lipschitz. It refutes the auxiliary
claim that a paid actual residual forces noncompression at every
stable order. The positive sigma>=1 statement remains intact and
its logarithmic/power thresholds are sharp in this family.

Any all-order direct proof therefore needs either an argument that
works despite this permissible envelope compression, a different
envelope at sigma<1, or additional information at a paired high/low
contact that excludes this example. The shared complementary-deficit
constraint has not been used to construct such a paired contact here.

Dependencies: the definitions and residual interface QLE, reproduced
above as used; RNC only for comparison of scope, not as a proof premise.
All estimates in this note are elementary and written out.

## SRS6. Radial extension in every velocity dimension

The same construction works in every fixed dimension n>=1. Replace
v^2 by |v|^2, use K(w)=kappa |w|^(-n-sigma), and take centers in
the ball |c|<=d0. The objective is strictly concave in the unchanged
core. Its vector stationarity equation is

    2B(c-v)=A v/sqrt(|v|^2+epsilon^2).

Thus v is parallel to c with the same orientation, |v|<=|c|, and
the identical bound |v|<=k epsilon/sqrt(1-k^2) holds. A whole fixed
n-dimensional center ball therefore collapses into an O(epsilon)
velocity ball. The global upper test remains phi=0.

Polar coordinates replace 2kappa in SRS4.1--3 by
|S^(n-1)|kappa, with exactly the same one-dimensional radial
integrals and the same critical order sigma=1. The uniform forcing
bound follows from the same Lipschitz/tail split; its two constants
are multiplied by |S^(n-1)|/2 relative to SRS2.2. In particular the
sharp threshold is not an artifact of a measure-zero velocity line.

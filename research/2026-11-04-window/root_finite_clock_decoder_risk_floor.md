# A uniform decoder-risk floor for the finite continuous-mark clock class

Date: 2026-11-04. Author: /root. Abbreviation: FDR.
Status: auxiliary theorem candidate; independent audit requested.
This closes the local-limit and positive-overlap interfaces of TSCM for
the finite continuous-mark class. It does not transfer the result to the
infinite-activity kernel in the authoritative target.

Inputs read in full: TJK, `regularization_three_jump_phase_krylov.md`,
`bfce06ef4905bb8bc576904d68816798a19d95c0`; TSCM,
`regularization_three_jump_spatial_compactness.md`,
`0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`; their separate challenge
audits. The only local analytic input below is the actual-law kinetic
Krylov estimate of Hao--Zhang, Theorem 2.7, arXiv:2609.15534v1.
Its progressively measurable diffusion scope and physical-time meaning
were freshly checked in the primary source. The positivity argument is
given directly; no uniform terminal-density assertion is used.

## FDR1. Uniform statement for two actual controls

Fix the constants in TJK1 and a compact set K of initial phases. There
exist structural epsilon_0>0 and c_*>0, also depending on K, such that
the following holds. For each 0<epsilon<=epsilon_0 take ANY two actual
TJK processes, indexed by i=0,1, with initial phases in K. Their rates
can be different and can depend on their full respective histories.
Let mu_i be their projected time-position occupation measures on
(0,1)xR^d. Then every common Borel decoder b:(0,1)xR^d->[0,1] satisfies

    int b dmu_0 + int(1-b)dmu_1 >= c_*.                    (FDR1)

For a balanced initial tag, the Bayes classification error is at least
c_*/2. Constants are asserted to exist by a compactness contradiction;
the proof does not provide an effective numerical value of c_*.

## FDR2. Every small-jump limit is an actual elliptic kinetic diffusion

Let epsilon_n decrease to zero and let one sequence of TJK processes
be given. Set

    A_t^n=(1/2)int ww^T n_t^n(dw),
    B_t^n=int_0^t A_s^n ds.

The matrix paths B^n are uniformly Lipschitz and satisfy, in quadratic
form order for s<t,

    lambda_A(t-s)I <= B_t^n-B_s^n <=Lambda_A(t-s)I.        (FDR2)

The velocity martingales have jumps bounded by R epsilon_n and bracket
2B^n. Their second moments are uniform. Their fourth moments and fourth
maximal moments are also uniform: the jump formula for |V|^4 bounds its
drift by C Lambda_A |V|^2+C Lambda_A R^2 epsilon_n^2,
and Doob's inequality then gives the maximal bound. Compact initial
phases only change the structural constant.

For completeness, continuity of possible limits follows from the usual
bounded-jump exponential martingale estimate. On any interval of length
h, conditionally on its starting past, each coordinate increment has
maximal tail at most

    2 exp[-c a^2/(Lambda_A h+R epsilon_n a)].             (FDR3)

The estimate follows by applying the exponential compensator to that
coordinate and optimizing its parameter; the bounded mark size bounds
the exponential remainder by the corresponding quadratic compensator.
A finite coordinate union and a time-grid covering show that for each
a>0 the probability of an a-oscillation on intervals of length h tends
to zero as h tends to zero, after limsup_n. Thus the velocities are
tight in the Skorokhod space and every limit is continuous. The exact
identity X_t^n=X_0^n+int_0^t V_s^n ds transfers this tightness to X.

Pass to a subsequential joint limit of (X^n,V^n,B^n), also passing the
initial phases to their limits. The uniform fourth moments permit
passage of the martingale identities for

    V_i^n-V_i^n(0),
    (V_i^n-V_i^n(0))(V_j^n-V_j^n(0))-2B_(ij)^n

against bounded continuous past-cylinder tests. Extension by the usual
monotone-class argument shows that V-V(0) is a continuous martingale
for the retained joint natural filtration and has bracket 2B.
FDR2 passes to the limit pathwise in the support of its joint law.

The Lipschitz path B has an almost-everywhere derivative A with the same
ellipticity bounds. A predictable version can be obtained from backward
difference quotients. The stochastic integral

    W_t=int_0^t (2A_s)^(-1/2)dV_s

has bracket tI and is a Brownian motion by the continuous martingale
characterization. Therefore the limit is an EXISTING kinetic diffusion

    X_t=X_0+int_0^t V_s ds,
    dV_t=sqrt(2A_t)dW_t,
    lambda_A I<=A_t<=Lambda_A I,                         (FDR4)

with progressively measurable coefficients. No Markov projection,
coefficient convergence as functions of phase, or uniqueness theorem
has been inserted.

## FDR3. A direct conditional martingale tube bound

Here is an elementary positivity fact used below. If M is a continuous
martingale starting inside a fixed smaller ball and
d<M>_t=2A_t dt with lambda_A I<=A_t<=Lambda_A I, then

    P(sup_(u<=h)|M_u|<r)>=c exp(-C h/r^2)                (FDR5)

when |M_0|<=r/2. The constants depend only on the displayed ellipticity
bounds and dimension. The same statement is conditional on an earlier
retained history.

To prove it, use phi(y)=(1-|y|^2)_+^m with one fixed integer m>=3.
Inside its unit ball, with q=1-|y|^2,

    A:D^2phi /phi
       =-2m tr(A)/q+4m(m-1)y^T A y/q^2 >=-C.            (FDR6)

The lower bound is finite uniformly: the positive q^-2 term controls
the negative q^-1 term near the boundary, and the interior is compact.
Stop the martingale at its first exit, apply Ito to
exp(Ct/r^2)phi(M_t/r), and use that phi is zero at the exit. The bounded
stopped process gives E[1_(no exit)phi(M_h/r)]>=exp(-Ch/r^2)phi(M_0/r).
Since phi<=1 and phi>=c in the half ball, FDR5 follows. This proof uses
ordinary-time uniform covariance, not merely an expected bracket bound.

Any deterministic phase can also reach an arbitrary small neighborhood
of any prescribed phase at a fixed positive time with positive
probability. Choose a C1 velocity path vbar connecting the endpoint
velocities and satisfying int vbar=the prescribed position displacement;
a quadratic velocity polynomial supplies both conditions. A Girsanov
tilt with progressively measurable vector
(sqrt(2A_t))^(-1)vbar'(t) adds this deterministic velocity drift.
Its energy is bounded by a deterministic multiple of int|vbar'|^2,
so the exponential is a true, strictly positive martingale. Under the
tilted law V-vbar is again a uniformly elliptic continuous martingale.
FDR5 gives a positive velocity tube probability; its integrated error
controls the position error. Equivalence of the two measures makes the
same phase-neighborhood event have positive probability originally.

No uniform lower bound in the target neighborhood radius is asserted
in this reachability statement. Only strict positivity is needed.

## FDR4. Local diffusion occupation is positive on every positive-measure set

Hao--Zhang's actual-law estimate gives a density for the phase occupation
of FDR4. After conditioning on a deterministic starting history and
kinetically rescaling a horizon of length C r^2, its consequence is

    E[int 1_A(t,X_t,V_t)dt | starting history]
       <=C r^2 [ |A|/r^(4d+2) ]^theta,                (FDR7)

for some theta>0, for sets A in that time interval. Constants are
uniform over the starting phase and the retained coefficients.
This is a TIME-INTEGRATED estimate; it does not bound a prescribed
terminal density.

Let E be any spacetime-phase Borel set of positive Lebesgue measure in
(0,1)xR^(2d). Take a kinetic Lebesgue density point
z_*=(t_*,x_*,v_*) with 0<t_*<1, and a sufficiently small r. Use the
kinetic cylinder

    B_r={ |t-t_*|<r^2,
          |v-v_*|<r,
          |x-x_*-(t-t_*)v_*|<r^3 }.

These fixed-shape homogeneous kinetic cylinders form a differentiation
basis, so |B_r\E|/r^(4d+2) tends to zero along r down to zero.
Let s=t_*-2r^2>0. From any phase in a sufficiently small predecessor
neighborhood of (x_*-2r^2 v_*,v_*), FDR5 gives a structural positive
probability that the velocity stays within a fixed small multiple of r
of v_* until t_*+2r^2. Integration of velocity then keeps the phase in
B_r throughout a central time interval of length r^2. Consequently
the conditional expected occupation of B_r is at least c r^2.

Subtract the occupation of B_r\E using FDR7. Density-point convergence
allows r to be chosen so that this subtraction is at most c r^2/2.
The conditional expected occupation of E is then strictly positive
uniformly over that predecessor neighborhood.

FDR3's reachability argument gives a positive probability of entering
the neighborhood at the deterministic time s from the original initial
phase. Condition there and apply the preceding estimate. Thus

    E int_0^1 1_E(t,X_t,V_t)dt >0                       (FDR8)

for every positive-measure E. Together with the Krylov absolute
continuity, this says that the phase occupation density is positive
almost everywhere. Its projected spatial occupation density is also
positive almost everywhere: apply FDR8 to E_x times a fixed velocity
ball for any positive-measure time-position set E_x.

The argument allows arbitrary progressively measurable A. In particular
two different retained diffusion controls cannot have disjoint spatial
occupation densities. No common state-dependent row is required here.

## FDR5. Strong spatial limits rule out a vanishing common-decoder risk

Suppose FDR1 were false. There would be epsilon_n down to zero, two
families with the fixed structural constants and initial phases in K,
and common decoders b_n whose displayed risks tend to zero.

Apply FDR2 and TSCM to both families along one common subsequence.
Their path-law limits are actual diffusions of the form FDR4, and their
spatial occupation measures converge in total variation to densities
m_0,m_1. These densities are the spatial occupations of the corresponding
path-law limits: test against bounded continuous compactly supported
functions and use continuity of the time integral along continuous
limiting paths. Thus their weak and strong measure limits agree.

Total-variation convergence changes the b_n risks by a quantity tending
to zero, although the decoders themselves need not converge. For every n,

    int b_n m_0 +int(1-b_n)m_1 >=int min(m_0,m_1).

By FDR4 both m_i are positive almost everywhere on (0,1)xR^d, so the
last integral is strictly positive. This contradicts the vanishing
risk and proves FDR1.

## FDR6. Research scope

The finite continuous-mark clock class now has actual power occupation,
strong spatial compactness, and a uniform asymptotic decoder-risk floor
despite arbitrary predictable feedback. These are properties of its
original laws, not of an independently blurred substitute.

The original stable-comparable kernel still has an infinite small-mark
component. It does not satisfy TJK1's finite density/rate bounds, and
its coarse-jump intervals are not affine flights. Neither suppressing
that component nor transferring a sharp native profile to the finite
clock law has been paid. The exact unrestricted Holder target remains
unresolved; FDR isolates a now-closed finite-clock comparison class.

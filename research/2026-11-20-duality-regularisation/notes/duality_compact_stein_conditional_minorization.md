# Compact conditional minorization for the existing Stein bridge

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **SCM34**.
Status: proved using an explicitly identified classical local parabolic
Harnack input, subject to independent audit. This is a statement about
the existing SDR auxiliary bridge, not a new physical kinetic law.
The constants are uniform over the original row parameter but depend on
the compact normalized-state range and on a positive remaining-time
window. No endpoint estimate uniform as s approaches one is claimed.

## SCM1. The external theorem used and why it is applicable

The primary source checked on 20 November 2026 is J. Lierl and
L. Saloff-Coste, *The Dirichlet heat kernel in inner uniform domains:
local results, compact domains and non-symmetric forms*,
[arXiv:1210.4586v2](https://arxiv.org/pdf/1210.4586), Theorem 5.2(ii),
with the associated bounded-domain kernel estimate in Theorem 7.9.
The only imported result needed here is this classical local fact:
local volume doubling and a local L2 Poincare inequality for a symmetric
strongly local regular Dirichlet form imply a local parabolic Harnack
inequality, with constants controlled by those local data.

For the smooth SDR approximations, write p_n=f_n gamma and

    L_n=(1/(2p_n)) div(p_n tau_n grad),
    c<=f_n<=C,          ell I<=tau_n<=L I.               (SCM1)

On every fixed Euclidean ball B_A, both the speed density p_n and the
conductivity p_n tau_n have uniform positive lower and finite upper
bounds. The energy is (1/2)int grad u.tau_n grad u p_n dx.
Its intrinsic distance is uniformly equivalent to Euclidean distance.
Local volume doubling and local Poincare follow from Euclidean balls,
the displayed comparability, and the elementary invariance of local
Poincare under uniformly equivalent length metrics; equivalently one
may use Euclidean cylinders in the weighted Moser proof. The local
constants depend only on d,ell,L,c,C,A, not on n or on derivatives of f_n
or tau_n. The form is symmetric and has no killing or skew part.
Thus the external theorem applies uniformly to all these smooth
approximations. This is an ordinary elliptic-in-velocity result; it
assumes none of the nonlocal kinetic regularity that the repository is
trying to prove.

The exact inherited construction used below is SDR,
`research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
blob **ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**, audited as
**50bf746595f4767f3edd423172babf6713d99673**. In particular SDR2 gives
the smooth stationary Markov laws and SDR3 takes ONE joint-parameter
weak limit. The limit need not have been proved Markov.

## SCM2. Uniform compact transition floor at the smooth stage

Fix A>=1 and 0<delta<T<infinity. There is

    c_min=c_min(A,delta,T,d,ell,L,c,C)>0

such that every smooth SDR law started from z in B_A satisfies

    P_n^z(Z_t in dy)>=c_min 1_(B_A)(y)dy,
                    delta<=t<=T.                       (SCM2)

Here is a derivation that does not require a boundary profile estimate.
Kill the smooth diffusion at the exit of B_(A+2). Its kernel relative to
p_n(y)dy is symmetric, positive, smooth inside the domain, and solves
the local weighted heat equation in y. The bounded bracket and the
linear drift -Z/2 give, from every z in B_A and before that exit,

    E sup_(u<=t0)|Z_u-z|^2<=C_A(t0+t0^2).

Choose 0<t0<delta/4 sufficiently small that the probability of leaving
B_(A+1/2) before t0 is at most 1/2. The killed kernel at time t0 has
integral at least 1/2 on B_(A+1/2). Since p_n has uniformly bounded mass
there, its value is at least a fixed positive number somewhere in that
ball. Apply a finite interior parabolic Harnack chain from that earlier
point to any (t,y), delta<=t<=T, y in B_A, staying in B_(A+1).
The number, scale, and time offsets of the cylinders can be chosen
using only A,delta,T and the metric comparability constants. All
cylinders remain a fixed positive distance from the killing boundary.
The resulting lower bound is uniform in n,z,y,t. Multiplication by
the lower bound for p_n on B_A gives SCM2 with respect to Lebesgue
measure. The full transition dominates this killed transition.

For completeness the Harnack-chain construction only needs an earlier
time t0 and a later time separated by at least 3delta/4. Subdivide a
straight segment between the two spatial points into finitely many
steps smaller than a fixed interior radius; use sufficiently small
parabolic cylinders to fit their total time inside that gap, then use
stationary spatial centers for any remaining time up to T. The usual
Harnack inequality compares a supremum on an earlier subcylinder to an
infimum on a later one, so a positive value at the first point is enough.
No positive lower bound at time zero and no coefficient derivative
bound uniform in n is used.

## SCM3. Pass the conditional bound through the actual joint weak limit

Let J_n(df,domega)=pi(df)R_(f,n)(domega) be exactly the joint laws used
in SDR3, and J their chosen weak limit. Fix deterministic s<t with
t-s in [delta,T]. Choose a continuous cutoff chi_A taking values in
[0,1], equal to one on B_(A-1), and supported in B_A. The smooth Markov
property and SCM2 give, for every nonnegative bounded continuous
functional G of f and the path up to s, and every nonnegative bounded
continuous endpoint test phi,

    E_(J_n)[G phi(Z_t)]
       >=c_min E_(J_n)[G chi_A(Z_s)] int_(B_A)phi(y)dy.  (SCM3)

All path evaluation maps appearing here are continuous in the local
uniform topology. First take G depending on a finite past window;
weak convergence gives the same inequality under J. Continuous past
cylinders determine finite Borel measures on the Polish full-past
space, so the inequality extends to every nonnegative bounded Borel
G measurable with respect to f and {Z_u:u<=s}. A countable determining
family of endpoint tests, followed by measure domination and monotone
convergence, gives the kernel inequality

    P_J(Z_t in dy | f, Z_u:u<=s)
       >=c_min chi_A(Z_s) 1_(B_A)(y)dy.                 (SCM4)

This passage uses a uniform lower inequality, not convergence of
conditional expectations and not convergence of the smooth transition
kernels. In particular it does NOT require that the limiting process
be Markov. Since f is retained in every past test, disintegration gives
SCM4 for pi-almost every f.

Use countably many rational A,delta,T,s,t and the same countable
endpoint-test family before disintegration. There is one parameter
null set. To use a right-continuous augmented natural filtration, apply
the bound at s_m down to s with s_m>s, choose slightly wider fixed
[delta,T], and use reverse-martingale convergence of conditional
expectations and continuity of Z. Completion by null sets changes
nothing. The same argument, or time integration followed by Fubini,
gives the assertion for almost every bridge fraction required in the
operational source integrals. SDR6's actual-atom covering measure then
ensures that no original physical clock atom meets the exceptional
parameter set. Initial-germ triviality is unnecessary.

## SCM4. Conditional receiving density on a fraction window

Let Q be an original exogenous mark and theta its original transported
row variance, c_-Q<=theta<=c_+Q. With the actual dilation

    W_s=sqrt(theta s) Z_(log s),

fix 0<s_-<s_+<1 and normalized core bounds A_0,A_1<infinity.
SCM4 with logarithmic time gap log(1/s) in
[log(1/s_+),log(1/s_-)] gives, on |W_s|<=A_0 sqrt(theta s),

    P(W_1 in dw | actual Stein past at s, row,Q)
       >=c_* theta^(-d/2)
                    1_(|w|<=A_1 sqrt(theta))dw.        (SCM5)

Choose A large enough to contain both normalized compact sets; the
cutoff equals one on the initial set. The constant depends on the
fraction window and normalized cores, and is uniform in the original
row, Q, and smooth approximation. Its total mass is at most one,
as guaranteed already by SCM2. Because SCM4 is a conditional endpoint
inequality on the existing bridge law, it also applies to the attached
physical endpoint conditional on the actual incoming data. The
unrevealed exogenous future clock may be retained independently.
It cannot be retained together with an extra disclosure of the
physical endpoint itself: such a disclosure would trivialize this
conditional endpoint distribution.

For any nonnegative original receiving height H_i(t,x,v), its literal
arithmetic-height bridge therefore obeys

    U_i(s)>=c_* theta^(-d/2)
       int_(|w|<=A_1 sqrt(theta)) H_i(t,x,v_pre+w)dw     (SCM6)

on that normalized current core. Unbounded heights follow by truncation
and conditional monotone convergence. If the chain is initially
constructed using an increasing concave cap rho_M, apply SCM6 to
rho_M(H_i), then let M increase after the finite-stage estimates.
The physical endpoint law and the original PDE source have not changed.

## SCM5. A uniform large-mark spatial receiving barrier

Here is one concrete native consequence with every geometric premise
specified. Consider two original incoming histories at the same physical
time, with spatial coordinates x_0,x_1 and sender velocities bounded
by V. Use the same exogenous mark Q>=Q_0>0 and fraction s in
[s_-,s_+]; their transported variances and bridge histories may differ.
Assume each satisfies its normalized current core condition in SCM5.
Choose A_1 large enough, depending only on V/sqrt(Q_0),c_-, that both
receiving lower balls contain the common physical velocity ball

    B_(sqrt(Q))(0).

Since theta_i is comparable to Q, SCM6 gives

    U_0(s)+U_1(s)
       >=c Q^(-d/2) int_(|v|<=sqrt(Q))
                         [H_0(t,x_0,v)+H_1(t,x_1,v)]dv. (SCM7)

Suppose the literal native pair barrier on that receiving ball is

    H_0(t,x_0,v)+H_1(t,x_1,v)>=L_alpha(delta_x)
                       when |x_0-x_1|<=delta_x.        (SCM8)

Then

    U_0(s)+U_1(s)>=c' L_alpha(delta_x),                 (SCM9)

with c' independent of Q. The factor Q^(-d/2) in the receiving lower
density cancels the volume Q^(d/2); replacing the common receiver ball
by a fixed velocity ball would unnecessarily lose this cancellation.

For the repository's normalized ZDH heights, SCM8 is supplied by the
same-velocity spatial modulus, with, up to its already explicit
normalization errors,

    L_alpha(delta_x)
      =[2 exp(-c0 alpha)-1
         -(1+C_s alpha)delta_x^(alpha/(1+sigma))]_+/alpha.

For fixed delta_x its alpha-down-to-zero limit is of order
(1/(1+sigma))log(1/delta_x)-C. It is not of order alpha^(-1)
unless the spatial points coincide (or their separation has the
corresponding exponentially small scale). At finite classical stage j,
the common receiver ball must lie inside the verified native box.
For each fixed Q this holds as j increases. Passage under an all-mark
integral still requires a dominating bound or a finite-Q truncation
with its genuine original tail retained.

If F_p(u)=(1+tau u)^(-p), SCM9 implies the pairwise feature estimate

    F_p(U_0)F_p(U_1)<=[1+tau c' L_alpha(delta_x)]^(-p),  (SCM10)

because (1+tau U_0)(1+tau U_1)>=1+tau(U_0+U_1).
For the exponentially damped power feature an additional factor
exp[-tau c'L_alpha] is available. These are same-channel receiving
bounds. They do not by themselves pay a complete history integral.

## SCM6. What remains for the strict rectangle gate

SCM5 is limited to a positive remaining logarithmic-time window and a
bounded normalized intermediate state. No uniform estimate for
s approaching one or for arbitrarily large normalized state is
asserted. RSC34's reverse endpoint concentration is useful for the
complementary endpoint-core geometry, but its upper concentration is
not itself a substitute for SCM5.

To improve the signed rectangle, one must apply SCM7--10 to the exact
observed posterior pairs and show that the discarded fraction/state
or receiver tails, and any near-spatial pair mass, are paid by the
retained original source or have the needed strict scale. The
nonnegative source reserve cannot be replaced by an untested endpoint
curvature budget. Thus this note closes a conditional transition input
that the original SDR construction did not state; it does not close the
native source-to-history transfer or the target theorem.

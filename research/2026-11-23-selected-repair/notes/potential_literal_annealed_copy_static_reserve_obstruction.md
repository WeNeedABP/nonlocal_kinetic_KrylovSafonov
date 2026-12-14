# A static obstruction for the literal annealed capped-copy reserve

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **LCO37**.
Status: proved static comparison obstruction; independent audit requested.
The actual capped RTO observer is retained. The fields below are not asserted
to be the exact native caps or to occur on an actual own-zero selected history.
This is not a counterexample to the target theorem.

## 1. The precise comparison being tested

Read HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; HPE37, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`, with audit
`132b081412c387b26b705eee181846295b51fede`; ACD37,
`repair_annealed_gaussian_copy_dilation_and_hinge_energy.md`, exact
`b5bca306e9c93890bfcfb041b2de0dd6b20ba282`; and FDT37,
`challenge_uncapped_decision_energy_static_reserve_test.md`, exact
`868d374acdf214110e32e0afbfb9cf7ef006b4ce`.
The full RTO35 and CFC35 sources and their matching audits were read
earlier in this run. Their exact versions are recorded in ACD37.

FDT ruled out comparison with the full UNCAPPED frozen-height decision
energy. The following test is different: it retains the WHOLE LITERAL
capped copy, including its new minimizing decision, and averages over
the actual RTO covariance law before making the comparison.

Fix 0<sigma<2, fixed positive observer intensity and cap, fixed physical
floor a_phys>0 and source constant delta>0, and fixed H>4L>0. On the
static class of smooth nonnegative complementary caps satisfying the
full clipped NCF receiving lower barrier, there do not exist finite
constants C_1,C_2 and any beta_0<1 such that uniformly

    E Copy F <= C_1 [a_phys E B_joint + E S_J]
              +(C_2/tau) Fbar [1+log(C_2/Fbar)]^beta_0.       (C1)

Here B_joint is the TRUE complete joint height/decision Bregman floor,
and S_J is its exact old-hinge-weighted curvature source. All physical
and observer marks are kept. In particular C1 also fails if C_1 is an
arbitrarily small fixed reserve fraction.

The necessary additional assumption cannot therefore be only the
static receiving barrier used in HAC/JBR. This does not exclude a
comparison that uses the actual native profile, its prior, and its
complete source-feasible history together.

## 2. Smooth wells and the exact one-dimensional experiment

Take d=1, fix a physical velocity v_*>3 and 0<c<1, and set
h_*=L(1-c). The prior consists of two equally weighted atoms

    z_0=(0,v_*), z_1=(0,-v_*).                              (C2)

For 0<r<1/8 choose smooth caps f_0,f_1, independent of position,
equal to h_* on the velocity intervals of radius r about v_* and
-v_* respectively, equal to H outside the corresponding intervals
of radius 2r, and between h_* and H in the intervening annuli.
The own well can be chosen even about its center. Use zero buffer
in this static test. The active supports are disjoint, so
max(f_0,f_1)=H at every phase point.

These fields satisfy the entire clipped NCF receiving lower barrier
used in HAC/JBR, with its fixed constants. If both opposite caps
are active, their velocity separation exceeds one, making its
positive-part logarithmic lower bound zero. If either is inactive,
that cap equals H and pays the full clipped barrier. This verifies
all receiving positions and velocities, including the tails. It
does not identify these fields with the native sharp-profile caps.

For every scalar-block phase Gaussian, put

    kappa^2=(Gamma^(-1))_vv,
    R_y=y_v+lambda y_x,
    lambda=(Gamma^(-1))_vx/(Gamma^(-1))_vv.

Under the Gaussian issued from either source, R_y is normal with
mean respectively v_* or -v_* and variance kappa^(-2). The exact
old minimizer and active source amplitudes are

    theta(y)=c tanh(kappa^2 v_* R_y),
    p_0=c-theta, p_1=c+theta.                              (C3)

Both are strictly positive at finite y. The wrong cap contributes
zero loss. Integrating the exact two-atom minimum gives

    F_Gamma=c^2 exp(-x^2/2) E_Z sech(xZ),
    x=kappa v_*, Z standard normal.                        (C4)

The phase position coordinate has been integrated out exactly.
This is not an independent-particle replacement of a posterior pair.

For later use, elementary integration on |Z|<=1/(1+x), and the
bound sech(xZ)<=2 exp(-x|Z|), give universal positive constants

    c_1 exp(-x^2/2)/(1+x)
      <=F_Gamma/c^2<=C_1 exp(-x^2/2)/(1+x), x>=0.        (C5)

The Euler balance also gives the exact linear-amplitude identity

    int mu(dz)dy K_Gamma(y-z) p_own(z,y)=F_Gamma/c.       (C6)

Indeed p_own^2=c p_own-s_own theta p_own, and the integral of the
last term vanishes at each output by the actual decision equation.

## 3. A full-mark upper bound for the TRUE joint floor and source

All constants in this section may depend on the fixed H/L,c,sigma,
and the fixed source/floor parameters, but not on r or Gamma. Write
F_Gamma(v) for C4 with v_* replaced by v while retaining the same
conditional covariance kappa^(-2). We claim

    a_phys B_joint(Gamma)+S_J(Gamma)
                <=C r^(-sigma) F_Gamma(v_*-4r).          (C7)

This upper bound is useful here because it makes a comparison
obstruction. It is not a lower physical-current estimate.

### 3.1 The large physical marks

At either sender the relevant own cap is at its minimum h_* and
the other cap is H. The exact joint Bregman of HCC is bounded above by

    D_joint(z,y,w)
       <=phi(h(z+(0,w)),theta(y+(0,w)))+C(H/L) p_own(z,y). (C8)

This follows directly from its definition: the old loss is
nonnegative, its own-height derivative is -2p_own/L, the other
height derivative is zero, and |Delta theta|<=2c. Thus no receiving
height or decision has been discarded.

The receiving loss in C8 vanishes outside the two radius-2r wells.
Inside a well it is at most the ideal own-label loss with cap h_*.
Under a shifted source Gaussian the regression coordinate then has
mean equal to the receiving well center plus some delta_v with
|delta_v|<=2r. For the positive well, the function

    p_v(y)=c[1-tanh(kappa^2 v y)]

is decreasing in y. If v'=v_*-2r, then p_(v_*)^2<=4p_(v')^2
pointwise: on y>=0 use monotonicity in v, and on y<0 use
p_(v')>=c and p_(v_*)<=2c. Moving its Gaussian mean down to v'
only increases the expectation. The negative well is identical
by reflection. Consequently, uniformly for all marks whose
receiver is in either well,

    int mu(dz)dy K_Gamma(y-z) phi_receiver
                              <=4 F_Gamma(v_*-2r).     (C9)

For each fixed sender/mark that can have a receiving feature the
same bound holds; summing the two equal prior weights preserves
the displayed constant. C6 and int_(|w|>=r)nu(dw)=C r^(-sigma)
now prove the C7 bound for every large physical mark, including
marks that change the active color.

### 3.2 The small physical marks

For |w|<r both sender height fields remain exactly constant. The
true joint Bregman is therefore exactly

    D_joint=[theta(R_y+w)-theta(R_y)]^2.                (C10)

The fundamental theorem of calculus and C3 give

    |Delta theta|^2
       <=w^2 int_0^1 |theta'(R_y+s w)|^2 ds,
    |theta'(y)|^2<=4 kappa^4 v_*^2 p_(v_*)(y)^2.        (C11)

The last bound uses sech^4<=4(1-tanh)^2; use the reflected bound
for the other sender. Applying C9 to the shifted Gaussian yields
an upper bound C w^2 kappa^4 v_*^2 F_Gamma(v_*-2r).

C5 supplies the uniform absorption

    kappa^4 v_*^2 r^2 F_Gamma(v_*-2r)
                              <=C F_Gamma(v_*-4r).     (C12)

Indeed the ratio of the two losses is at most
C exp(-c kappa^2 v_* r), and
(kappa^2 v_* r)^2 exp(-c kappa^2 v_* r) is bounded.
The factors 1+x in C5 have ratio bounded by one in the needed
direction. Since sigma<2,
int_(|w|<r)|w|^2nu(dw)=C r^(2-sigma). This proves C7 for the
entire singular small-mark core as well.

### 3.3 The exact curvature source

The own cap is constant on its radius-r plateau and takes values
in [h_*,H]. Therefore its full absolute paired curvature at the
source is bounded by C H r^(-sigma). The wrong old hinge is zero.
Using C6 in the exact source definition gives

    S_J=(2delta/L)int mu K p_own J_own
                         <=C r^(-sigma)F_Gamma(v_*).  (C13)

Equations C8--C13 prove C7. In particular the proof has not replaced
the joint floor by the uncapped frozen-height decision energy.

## 4. Exact annealed overlap as a Laplace transform

For the FULL scaled RTO covariance, CFC and ACD give

    kappa=tau^(-1/sigma)sqrt(g),
    rho=v_* tau^(-1/sigma), u=rho^2,                   (C14)

where the positive scalar g has a law independent of tau. Define
the normalized annealed risk and its logarithm by

    f(u)=Fbar/c^2
        =E_g[exp(-gu/2) E_Z sech(sqrt(gu)Z)],
    ell(u)=-log f(u).                                 (C15)

There is a useful positive Laplace representation. For a standard
one-dimensional auxiliary Brownian motion, let T_z be its first
exit time from (-|z|,|z|). Solving the elementary boundary ODE
(1/2)v''=s v with v(+-|z|)=1 gives

    E exp(-s T_z)=sech(|z|sqrt(2s)).                   (C16)

This auxiliary random variable is used only to represent the
scalar integral; it is not substituted for a physical history.
Take T_Z independent of g. Then exactly

    f(u)=E exp[-u A], A=g(1+T_Z)/2>0.                 (C17)

Thus ell is smooth, strictly increasing and concave on u>0,
ell(0)=0, and ell(u) tends to infinity. Equivalently its inverse
U(n)=ell^(-1)(n) is increasing and convex with U(0)=0. Directly,
ell' is the mean of A under its exponential tilt and
ell'' is minus its variance. All positive-u derivatives used here
are justified by the boundedness of A^k exp(-uA).

Only broad growth bounds are needed. The normalized conditional
velocity variance g^(-1) is at most the normalized full covariance
norm Q, and CFC gives E exp(cQ)<infinity at some c>0. Hence

    f(u)<=E exp[-u/(2Q)]<=C exp(-c sqrt(u)).            (C18)

For the last bound split Q at sqrt(u). Conversely, the event
g<=G has positive probability for some fixed finite G. C5 gives
f(u)>=c exp(-Gu/2)/(1+sqrt(Gu)). Consequently, for all large u,n,

    c sqrt(u)<=ell(u)<=C u,
    c n<=U(n)<=C n^2.                                (C19)

No sharp covariance-tail asymptotic and no independence of loss
from g have been assumed.

## 5. Selecting legal ages and well radii

Fix p=3. Since U(n)/n^p tends to zero by C19, there is an unbounded
sequence n_j of record minima relative to a fixed initial n_0:

    U(n_j)/n_j^p<=U(s)/s^p for n_0<=s<=n_j.            (C20)

For example minimize that continuous function on [n_0,N] and take
a subsequence of minimizers tending to infinity. Its left derivative
at a record minimum is nonpositive. Thus

    U'(n_j)<=p U(n_j)/n_j.                            (C21)

The record property and convexity also give, for large j,

    U(n_j)-U(n_j-1)
       >=U(n_j-1)/(n_j-1)
       >=U(n_j)/(2n_j).                              (C22)

The first inequality follows by integrating U'(s)>=U(s)/s and
using monotonicity; the second uses C20 with s=n_j-1.

Put rho_j=sqrt(U(n_j)) and choose

    tau_j=(v_*/rho_j)^sigma,
    r_j=c_0 v_*/n_j, 0<c_0<=1/64.                    (C23)

These are positive legal ages tending to zero, and eventually
the radii satisfy all well restrictions in section 2. For each j
use the corresponding smooth well fields of radius r_j.
Equation C22 implies

    U(n_j)(1-4r_j/v_*)^2>=U(n_j-1).                  (C24)

Indeed the decrement of its left side from U(n_j) is at most
8c_0 U(n_j)/n_j. Therefore the exact annealed shifted overlap in C7
obeys

    Fbar_(v_*-4r_j)(tau_j)<=e Fbar_(v_*)(tau_j).       (C25)

All expectations in C25 use the same actual scaled RTO law g.
There is no change to the receiving observer or its intensity.

## 6. The LITERAL whole copy dominates both proposed resources

There is a coordinate correction to keep in this same-position
experiment. C2 is fixed in CURRENT PHYSICAL coordinates, whereas
ACD's exact dilation formula holds with the prior fixed in the
terminal free chart. In current physical coordinates the future
covariance is

    Gamma_t=int min(b,A_cap(T-s)^(2/sigma))
                         (t-s,1)^T(t-s,1) N(ds,db).

It has the C14 scaling law, but changing t also shears every
retained future covariance vector. Put E=[[0,1],[0,0]] and let
D_sh be covariance differentiation in direction
E Gamma+Gamma E^T. The actual boundary Poisson identity is

    partial_t E F(Gamma_t)=E D_sh F-E Copy F,
    E Copy F=partial_tau Fbar+E D_sh F.                (C26)

This can first be proved with finite observer cutoffs by moving
the retained vectors and deleting boundary marks separately.
The positive-age Gaussian inverse and covariance moments justify
the same limit as in ACD. The copy in C26 includes its actual new
minimizer and all finite-copy adaptation exactly once.

For this particular experiment the extra shear has the favorable
sign. Write Gamma=[[A,B],[B,C]], with B<0 for its actual future
vectors, and S=C-B^2/A=kappa^(-2). Under that shear,

    D_sh S=-2BS/A>=0.

The exact two-atom risk C4 is increasing in S, either by common
Gaussian convolution or its explicit Laplace representation.
Consequently D_sh F>=0 for every realized covariance. Therefore

    E Copy F>=partial_tau Fbar
              =[2u ell'(u)/(sigma tau)]Fbar.           (C26a)

No pathwise future mark has been rescaled, no terminal-coordinate
identity has been applied to the wrong fixed prior, and no
uncapped observer has been introduced.

At the chosen ages, ell'(U(n_j))=1/U'(n_j), so C21 proves

    E Copy F >=[2n_j/(sigma p tau_j)]Fbar.             (C27)

On the other hand C7 and C25 imply

    a_phys E B_joint+E S_J<=C r_j^(-sigma)Fbar.         (C28)

Relative to the right side of C27, C19 and C23 yield

    tau_j r_j^(-sigma)/n_j
       =c_0^(-sigma)n_j^(sigma-1)/U(n_j)^(sigma/2)
       <=C n_j^(sigma/2-1) ->0.                      (C29)

This is where the full range sigma<2 enters. Since
Fbar=c^2 exp(-n_j), any fixed subcritical Osgood remainder has ratio

    [Fbar/tau_j][1+log(C/Fbar)]^beta_0
      / [n_j Fbar/tau_j] <=C n_j^(beta_0-1) ->0.       (C30)

Equations C27--C30 contradict C1 for any fixed finite C_1,C_2 and
beta_0<1. The same argument applies to any remainder
(Fbar/tau) omega(log(C/Fbar)) with omega(n)=o(n).

## 7. Exact scope and remaining constructive opening

The prior C2 is atomic, and the smooth well radius changes along
the testing sequence. The static fields satisfy nonnegativity,
complementarity, and the entire clipped NCF receiving barrier,
but this note does NOT produce the exact native cap construction,
an own-zero entrance, a common source-feasible history, or the
actual HSL-selected positive-time prior. In particular no statement
about a fixed native profile's complete evolution follows.

The result sharpens FDT in one specific way: retaining the literal
capped copy and its real covariance average does not, by itself,
restore a static bound by the joint floor plus its old weighted
curvature source and a subcritical Osgood loss. Both sources of
receiving geometry in JBR are present in this test.

A successful complete comparison may still use actual positive-time
prior spreading, a native cap/history restriction stronger than the
receiving barrier, or a signed height regularizer such as LGR with
its separate activation/history obligation. Those additional
resources are neither contradicted nor proved here.

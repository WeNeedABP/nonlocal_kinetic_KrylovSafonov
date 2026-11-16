# Live Bayes entropy has a paid collision current and an unpaid terminal-prior defect

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Abbreviation: **LBE**, version 1.
Status: finite-rate auxiliary entropy reduction; independent audit requested.
Scope: d=1, the OAH actual source/anchor ensemble. The terminal-prior
comparison in LBE15 is OPEN. No target theorem is claimed.

The parent proposed optimizing the entropy predictor under the LIVE
observed ensemble so that no rough reference row appears. This does
pay the collision current: OAH's actual-row adjoint acts on nonnegative
posterior entropy scores. The exact remaining issue is terminal exit.
The entropy derivative uses the LIVE posterior at the exiting points,
whereas native fine fidelity pays the EXIT population's own entropy.
Their difference is a nonnegative, explicit conditional Bregman defect.

## 1. Same actual live ensemble and its vector measures

Use OAH v1's literal sources B_I, true intervals s<T<B, anchor weight
B-T, positive shear density pi(e)=e^2 chi(e)1_(e>0), source ground
weight rho_e(v_s), and actual cutoff q^(g_e) continuations. The native
source interval lies strictly inside (0,B). No Markov projection of
the physical paths is substituted.

At physical time r, observe

    Y_r=(X_r-(T-r)e,V_r+e).                         (LBE1)

Keep the immutable source color I. Sum all sources already born and
anchors T>r, hiding the source coordinates, e and T. Let g_I(r,dY)
be the resulting finite observed measures, and g=g_0+g_1. Let b_I(r,dY)
be their literal birth measures per unit r, and let l_I(r,dY) be the
true-anchor exit measures per unit r, obtained by putting T=r and
retaining weight B-r. These are the measures underlying HEB1--3,
before applying any prescribed harmonic predictor.

At positive physical cutoff delta, the vectors have densities in Y.
For a birth with T>s and fixed original source x, the map
(e,v_s)->(Y_x,Y_v) has determinant T-s>0. The genuine source velocity
has a Lebesgue density, and pi has a density; nonnegative integration
over T and x therefore gives an absolutely continuous birth measure.
In free coordinates (Y_x-rY_v,Y_v), every physical jump is the fixed
translation (-rw,w). Multiplying by latent rates and summing the
finite-rate jump series preserves absolute continuity.

For the exit measure, condition on source time s<r, source x, and a
finite sequence of physical jump times and marks. Kinematics gives

    X_r=x+(r-s)v_s+sum_j(r-t_j)w_j,
    V_r=v_s+sum_j w_j.

The map (v_s,e)->(X_r,V_r+e) has determinant r-s>0. Its nonnegative
path weight may depend measurably on v_s,e but does not change this
absolute-continuity argument. Integration over all histories and s
gives a density for l_I for almost every r. The diagonal s=r has zero
source-time mass. No uniform bound on any of these densities is claimed.

The finite natural rate is bounded by C_delta uniformly in e. The
integrated birth and exit masses are finite by OAH4. Their forward
equations in free coordinates are consequently absolutely continuous
L1 curves with finite-measure birth and exit terms. This is the exact
finite-rate setting used below; no full-activity posterior trace is
asserted.

Transport in Y is COMMON: Y_x'=Y_v, and physical marks send
Y to Y+(0,w). Passing to free coordinates removes transport without
requiring a velocity first moment or a spatial posterior derivative.

## 2. A clipped homogeneous Bayes entropy with nonnegative scores

Fix 0<eta<=1/4 and chi_0=1-2eta. Let H be binary entropy. For a pair
z=(z_0,z_1)>=0 with mass m=z_0+z_1>0 and p_i=z_i/m define

    Phi_eta(z)=m[H(eta+chi_0 p_0)-H(eta)],
    v_i=eta+chi_0 p_i.                             (LBE2)

Set Phi_eta(0,0)=0. This perspective is concave, nonnegative,
positively one-homogeneous, and zero on either coordinate axis.
Its supergradient scores on the positive cone are

    gamma_i(p)
      =-chi_0 log v_i-eta(log v_0+log v_1)-H(eta).  (LBE3)

They satisfy

    0<=gamma_i<=chi_0 L_eta,
    sum_i z_i gamma_i(p)=Phi_eta(z),               (LBE4)

where L_eta=log((1-eta)/eta). Nonnegativity follows also from
concavity and homogeneity: adding t times either axis vector cannot
decrease Phi_eta, since Phi_eta is superadditive and vanishes on that
axis. The displayed score formula gives the upper bound by taking
the opposite-axis endpoint.

At g=0 choose p=(1/2,1/2) for definiteness. In the pointwise absolutely
continuous L1 representatives, each nonnegative g_i has derivative
zero almost everywhere on its zero set. The bounded-score perspective
chain rule therefore holds with this convention. No uncontrolled
logarithm at a zero posterior is used.

Define the actual live Bayes entropy

    R_eta(r)=int Phi_eta(g_0(r,Y),g_1(r,Y))dY.       (LBE5)

It is finite and absolutely continuous at positive delta. Its value
at r=0 and r=B is zero, because the live population is empty there.

## 3. The entire physical collision current is bounded below

At a fixed actual original path and r, use OAH's xi=(T-r)e,
G(e)=g(v+e), and exact density

    m_(r,xi)(e)=(B-r)chi(e)(e-xi/(B-r))_+ W_r^e.

Freeze the ACTUAL original even row a(w)=q(r,x,v,w). At a physical
jump the entropy score is the fixed bounded observable function

    phi_I(e,xi)=gamma_I(p_r(x-xi,v+e)).

The index I here is the immutable COLOR index, not a varying native
value coordinate. OAH's adjoint lower bound gives

    int m L_a^G phi_I de
       =int G^2 phi_I L_a^G(m/G^2)de
       >=-C int m phi_I de,                       (LBE6)

because phi_I>=0. This is the direction needed for concave Bayes
entropy. Both the physical receiving row and the posterior test are
kept literal. There is no q evaluated at a sheared reference state.

After summing actual paths, true anchors and colors, the right side
is -C sum_I int g_I gamma_I=-C R_eta. Thus the complete collision
contribution satisfies

    Collision_eta(r)>=-C R_eta(r).                 (LBE7)

The constant is structural and independent of eta, the physical
cutoff and individual native coefficient derivatives. The parameter
score bound is used for finite-rate legitimacy, not multiplied by a
physical cutoff rate in LBE7. Transport has already been removed by
the common free-coordinate map.

## 4. Literal births inject a positive entropy amount

The exact birth derivative is sum_I int b_I gamma_I(p_live). By
concavity and homogeneity,

    sum_I b_I gamma_I(p_live)>=Phi_eta(b_0,b_1).    (LBE8)

The OAH source-kernel lower bound gives b_0,b_1>=c on one common
positive-measure set of physical source times and observed phase.
Monotonicity and homogeneity of Phi_eta then show

    int_0^B int Phi_eta(b_0,b_1)dY dr >=c_eta>0.     (LBE9)

The constant is positive for every fixed eta<=1/4. This is a literal
birth injection, and not a lower bound on a terminal entropy or an
assumed live density.

## 5. Exit cross-entropy splits into a paid entropy and an unpaid defect

Let l=l_0+l_1 and, where l>0, q_I=l_I/l be the posterior within the
population exiting at the true anchor r. The exact exit contribution
to the live entropy derivative is

    ExitScore_eta(r)=sum_I int l_I gamma_I(p_live)dY. (LBE10)

Concavity and homogeneity give the exact nonnegative decomposition

    ExitScore_eta(r)
      =int Phi_eta(l_0,l_1)dY+B_exit,eta(r),

    B_exit,eta(r)
      =int l [sum_I q_I gamma_I(p_live)
                       -Phi_eta(q_0,q_1)]dY >=0.    (LBE11)

The bracket is the Bregman divergence of the convex function
-Phi_eta restricted to the unit simplex, oriented from q to p_live.
It is NOT the entropy of the exit posterior.

The native common predictor U_delta(r,Y) pays the integrated exit
entropy itself. At the true anchor the spatial shear is zero, so its
own-bit error under l is exactly the actual fine quantity used in
OAH/FCL. If its integrated error is a, then binary entropy concavity
(or the elementary binary prediction-error bound) gives

    int_0^B int H(q_0)l dY dr
                          <= a log(e M_exit/a).     (LBE12)

The clipped entropy satisfies Phi_eta(q)<=H(q), by the independent
Bernoulli exclusive-or inequality used in HPC3. Hence LBE12 also
bounds the first term of LBE11, uniformly in eta. FCL/OAH's legal
cutoff passage makes a<=C d in the native limit. Source and exit
masses are fixed structural finite quantities.

There is no corresponding bound for B_exit,eta from this argument.
The posterior p_live includes populations with POSITIVE spatial
offsets (T-r)e, while q is the zero-offset exit posterior. Their
conditional priors need not agree.

An exact algebraic test isolates the issue. At one observed point let
p_live=(1/2,1/2), q=(1,0), and let l>0. The exit population has zero
own posterior entropy and admits a perfect classifier. Nevertheless

    ExitScore_eta=l[log 2-H(eta)]>0,
    B_exit,eta=ExitScore_eta.                       (LBE13)

Thus exit fidelity alone cannot algebraically bound the live exit
score by a vanishing quantity. LBE13 is only a prior-comparison
obstruction; it is not an actual native trajectory family or a
classical target counterexample.

## 6. Exact remaining terminal-prior gate

The finite-rate entropy derivative, common transport cancellation,
LBE7 and LBE8 yield

    R_eta'(r)>=int Phi_eta(b)dY-C R_eta(r)
                   -int Phi_eta(l)dY-B_exit,eta(r). (LBE14)

A sufficient new estimate is the TIMEWISE bound

    B_exit,eta(r)<=C_1 R_eta(r)+epsilon_delta(r),
    epsilon_delta>=0,
    limsup_(prescribed native limits) int epsilon_delta=0,    (LBE15)

with structural C_1. A vanishing bound for the entire weighted exit
defect is another sufficient, stronger route. Under LBE15 an
integrating factor in LBE14, using R_eta(0)=R_eta(B)=0, forces the
positive birth injection LBE9 to be bounded by the vanishing exit
entropy LBE12 and error. This would close this d=1 native source
contradiction. The estimate is OPEN.

Without LBE15, LBE14 instead proves that a native family with d->0
must retain a nonvanishing integrated terminal-prior defect. It does
not show that such a family exists or supply a counterexample.

Conditioning the live posterior on T would align each cohort's
terminal predictor and remove this particular mixing of terminal
priors. But then the test is gamma_I(p_(r,T)(Y)). At fixed xi,
changing e to e+w changes T to r+xi/(e+w); the physical receiver
keeps T fixed. Thus LBE6 no longer represents the physical collision
operator. The added anchor dependence is a genuine new term, not
covered by the hinge adjoint.

## Sources and provenance

OAH v1 `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob `eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; HEB v1
`native_hinge_entropy_balance_and_timewise_reference_gate.md`, blob
`1f9a611696652bb792203a8d526f492b6f70ba13`; and the exact FCL, GSL,
EGLP/GPC and HPC versions listed there. The independent Fourier
audit of IAA/OAH/HEB is
`../audits/fourier_audit_integrated_anchor_and_one_sided_hinge.md`,
blob `d064b57dbfbea177e3cb63b68dd8547887d09671`.

The parent proposed the Bayes-posterior variation and independently
reconstructed the collision sign and terminal-prior concern. This
note supplies the bounded-score perspective, finite-rate density and
chain details, exact birth/exit decomposition and conditional gate.
An independent version-specific audit of this new note is requested.

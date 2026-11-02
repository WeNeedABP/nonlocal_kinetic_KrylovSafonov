# Actual observation identifies a canonical pressure--quantile product

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary theorem; independent reconstruction requested.
The global second-moment scope is explicit. No entropy chain rule or
resolution of the target is asserted.

## CPP1. Statement

Let (X,V) be an actual scalar kinetic process on a finite time strip,
with continuous X, X'=V, and a square-integrable cadlag martingale V.
Assume

    E|X_s|<infinity,       E sup_[s,T]|V_t|^2<infinity,

and nonatomic spatial laws on the open buffered strip under discussion.
The bounded-jump auxiliary laws already used in MAP/QHI satisfy this
moment scope. No small-contrast hypothesis, unweighted crossing bound,
or spatial absolute continuity is assumed.

Write R_t=F_t(X_t), Q(t,m) for the spatial quantile, and

    u(t,m)=E[V_t | R_t=m],
    e(t,m)=E[V_t^2 | R_t=m],
    H(t,m)=integral_0^m Q(t,r)dr,
    Pi=-H_tt>=0,             Z=H_mm>=0.

The rank is uniform at every deterministic time. The functions u and e
are defined in spacetime disintegration, so u is in L2 and e is in L1
on the full time--mass strip. Let ell=dt dm. Define the very weak
Hessian determinant of H by

    Det D2 H
      =partial_tm(H_t H_m)
       -(1/2)partial_tt(H_m^2)
       -(1/2)partial_mm(H_t^2).                      (CPP1)

All products in this definition are locally integrable: H_t and H_m
are locally bounded by the first-moment estimates in MAP/BHS. Then

    Det D2 H = - e ell.                              (CPP2)

For ANY nonnegative smooth compactly supported two-dimensional
approximate identity rho_delta, mollify H directly on an interior
buffer and set

    H_delta=rho_delta*H,
    pi_delta=-H_(delta),tt,
    q_delta=H_(delta),mm,
    u_delta=H_(delta),tm.

The nonnegative measures satisfy

    pi_delta q_delta ell  -> (e-u^2) ell             (CPP3)

weakly on compact interior sets. In particular a WHOLE ordinary graph,
V=u(t,R_t) for dt times probability almost every point, implies

    integral_K pi_delta q_delta ->0                  (CPP4)

for every compact interior K. This is a full positive product limit,
stronger than BHS's harmonic-overlap limit. The proof uses an actual
spatial observation and then transfers its limit through CPP1; it does
not declare a product of arbitrary singular measures.

## CPP2. Add independent spatial observation without changing velocity

Let N be an independent standard Gaussian, fixed along each path, and
put X^epsilon_t=X_t+epsilon N. This is still an actual kinetic process
with the same V and X^epsilon'=V. Its spatial law mu^epsilon is the
Gaussian convolution of mu, with smooth strictly positive density
rho_epsilon. Let F_epsilon be its CDF, Q_epsilon its quantile, and

    R^epsilon_t=F_epsilon(t,X_t+epsilon N).

Both R^epsilon_t and R_t have uniform law on (0,1). Moreover

    R^epsilon -> R in probability under dt dP dP_N. (CPP5)

For example, at each fixed t, continuity of F_t and the standard
uniform convergence of convolutions of a continuous CDF prove this;
bounded convergence integrates in t. One can alternatively use joint
continuity of the actual CDF on compact buffered sets. No rate is used.

The old rank determines X up to its usual null set:
X_t=Q(t,R_t). Conditional on (t,R_t), the independent N carries no
additional information about V. Therefore, if T_epsilon denotes the
positive conditional-expectation operator

    (T_epsilon g)(t,m)
        =E[g(t,R_t) | t,R^epsilon_t=m],

then the observed conditional moments are exactly

    u_epsilon=T_epsilon u,
    e_epsilon=T_epsilon e.                           (CPP6)

For 1<=r<infinity this operator is a contraction on Lr(dt dm), and

    T_epsilon g -> g strongly in Lr(dt dm)            (CPP7)

for every g in that space. To prove the last statement, first take g
bounded continuous on the closed time--mass rectangle (or compactly
supported with the usual endpoint approximation). Jensen gives

    ||T_epsilon g-g||_Lr^r
       <= E integral |g(t,R_t)-g(t,R^epsilon_t)|^r dt
       ->0

by CPP5. Continuous functions are dense in Lr, and contraction proves
the general case. Consequently

    u_epsilon ->u in L2,
    e_epsilon ->e in L1,
    e_epsilon-u_epsilon^2 ->e-u^2 in L1.             (CPP8)

The final quantity is the observed conditional variance. Under the
whole graph it tends to zero even though the observed law itself is
not a graph.

## CPP3. Exact observed Hessian identity

Let

    U_epsilon(t,x)=E[(x-X_t-epsilon N)_+],
    H_epsilon(t,m)=sup_x {m x-U_epsilon(t,x)}.

This H_epsilon is the partial Legendre transform of an ACTUAL spatially
observed law. It is not the direct two-dimensional mollification
H_delta in CPP1.

Write the observed physical moment densities rho_epsilon,J_epsilon,
P_epsilon. MAP's actual martingale product gives

    (U_epsilon)_xx=rho_epsilon,
    (U_epsilon)_tx=-J_epsilon,
    (U_epsilon)_tt=P_epsilon.

For fixed epsilon the second moments bound P_epsilon locally; the
strictly positive rho_epsilon has a positive lower bound on compact
physical rectangles. The partial Legendre chain rule therefore gives
almost everywhere, equivalently after harmless interior time smoothing
and its removal,

    (H_epsilon)_mm=1/rho_epsilon(t,Q_epsilon),
    (H_epsilon)_tm=u_epsilon,
    -(H_epsilon)_tt
       =[P_epsilon-J_epsilon^2/rho_epsilon](t,Q_epsilon).
                                                            (CPP9)

Multiplying its diagonal entries cancels the observed density:

    [-(H_epsilon)_tt](H_epsilon)_mm
       = e_epsilon-u_epsilon^2,

    det D2 H_epsilon=-e_epsilon.                    (CPP10)

This is an identity in the UNIFORM mass variable. There is no density
factor missing from the conditional variance on the right.

## CPP4. The determinant limit is legal

The spatial hinge is 1-Lipschitz, so

    sup_(t,x)|U_epsilon-U|<=epsilon E|N|,
    sup_(t,m)|H_epsilon-H|<=epsilon E|N|.            (CPP11)

The second inequality is the elementary stability of a supremum under
a uniform perturbation. On a compact buffered mass strip the Q_epsilon
are uniformly bounded by the first position moments. The cumulative
momenta

    (H_epsilon)_t(t,m)=integral_0^m u_epsilon(t,r)dr

are uniformly bounded by E|V_t|. Uniform convergence, convexity in m,
and concavity in t imply convergence of the corresponding first
derivatives at their almost-everywhere differentiability points.
The bounds therefore give

    grad H_epsilon ->grad H strongly in L2_loc.      (CPP12)

One may also get convergence of the time component directly from
CPP8 and its cumulative representation. No convergence of second
derivatives as functions is required.

For a smooth function, the determinant equals CPP1 by direct
differentiation. CPP12 makes every gradient product in CPP1 converge
in L1_loc. Thus the very weak determinants converge as distributions.
CPP10 and the strong L1 convergence of e_epsilon prove CPP2.

Now mollify H directly. Its mixed derivative is u ell by MAP/BHS, so
u_delta->u strongly in L2_loc. Its first derivatives also converge
strongly in L2_loc. Applying CPP1 again,

    -pi_delta q_delta-u_delta^2
        =det D2 H_delta -> -e

in distributions. Hence pi_delta q_delta->e-u^2 distributionally.
The measures are nonnegative. Testing against a smooth cutoff equal
to one on a compact K gives locally uniform mass bounds; distributional
convergence is therefore weak convergence of Radon measures. Under
the whole graph, the limiting positive measure is zero, and the same
cutoff proves CPP4.

## CPP5. Scope and the remaining gap

CPP2--4 retain the actual martingale moment identity in physical space.
They exclude abstract saddle examples whose continuous pressure
density charges a singular Stieltjes measure, even when those two
measures are mutually singular as bare spacetime measures. In this
sense CPP4 pays a compatibility condition that BHS3 did not express.

This note deliberately proves the finite global second-moment case
first. MAP8's full-tail H^p extension requires a separate localization
of the conditional second moments in the rank-coupling proof; it is
not claimed here merely from formal similarity.

The energy renormalization is still unpaid. For a direct smooth H_delta,

    partial_t(u_delta^2/2)
       +partial_m(u_delta pi_delta)
       =pi_delta partial_m u_delta
       =pi_delta partial_t q_delta.

CPP4 controls pi_delta q_delta without a rate. It does not by itself
control the last derivative-weighted expression, and no factor
delta^(-1) is discarded. A legal temporal difference argument or a
source-sensitive chain rule remains necessary. The new concrete input
is the full positive product limit CPP4, not that missing conclusion.

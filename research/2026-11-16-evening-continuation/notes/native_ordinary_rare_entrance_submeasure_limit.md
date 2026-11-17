# A genuine ordinary rare-entrance submeasure for the high-velocity limit

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **HVE26**, version 1.
Status: complete scoped candidate; independent audit requested.
No ordinary affine-risk or damping separation is claimed.

This proves an actual rare-entrance measure from the unchanged ordinary
law. It uses exact marked compensation and HVL's high-start continuation.
It is stronger than a pointwise jump-kernel scaling, but remains a WEAK
measure limit; that distinction matters for optimizing a predictor.

## 1. Exact ordinary population and selected marks

Keep the fixed row and full natural law of OEX/HVL: original q=1,
g(v)=c_g<v>^(-m), m=d+sigma, X'=V, and the SAME compact-X,
eta-born ordinary process. Work up to a fixed physical time t>0.

Choose a fixed entrance-time interval [a,b] contained in (0,t).
Choose a nonnegative continuous compactly supported state cutoff
chi(x,v)<=1, and a compact receiver annulus K away from zero.
For definiteness K may be a closed Euclidean annulus whose boundary
has Lebesgue measure zero. No source population is substituted.

At an actual velocity jump time s in [a,b], with prestate (X_s,V_(s-)),
mark it accepted with probability

    chi(X_s,V_(s-)) 1_(V_s/D in K),

using an additional independent uniform mark. This only selects
a subevent of the actual full path; it does not change its dynamics.

Write N_D for the number of accepted marks. Put

    P_*=d+2sigma=2m-d.

Since chi has fixed compact velocity support and K stays away from
zero, the accepted predictable rate is bounded GLOBALLY by

    lambda_D(s)<=C_chi,K D^(-P_*).                   (HVE1)

Outside the compact parent support it is zero. Thus the marked
count has a bounded rare intensity under every subsequent history.

## 2. Exact kernel scaling and multiple-mark error

In receiving variables, the actual jump measure is

    J(v;du)=[g(u)/g(v)]|u-v|^(-m)du.

Uniformly for v in the compact parent support and u in K,

    D^(P_*) J(v;Ddu)
        -> [c_g/g(v)]|u|^(-2m)du.                   (HVE2)

Both sides retain the original raw stable normalization. A common
integrable bound holds on K.

The count bound HVE1 gives

    E N_D<=C D^(-P_*),
    E[N_D(N_D-1)]<=C D^(-2P_*).                     (HVE3)

For the second inequality, write the factorial count as twice the
integral of the previous count against the predictable intensity,
then use HVE1 and the first inequality. Independence of successive
accepted events is not required.

Consequently, for every bounded terminal functional F of the actual
path,

    |E[N_D F]-E[1_(N_D>=1)F]|
       <=||F||_infinity E[(N_D-1)_+]
       <=C||F||_infinity D^(-2P_*).                 (HVE4)

Thus the counted measure and the TRUE path submeasure N_D>=1 have
the same first rare-order limit. The latter is a positive submeasure
of the unchanged ordinary path law, even after the auxiliary marking
variable is integrated out.

## 3. Actual terminal rare-entrance limit

Let Phi be bounded and continuous on R^d times R^d and use the
actual terminal functional

    F_D=Phi(X_t/D,V_t/D).

Exact marked compensation followed by the actual Markov property
after the selected receiving jump gives

    E[N_D F_D]
      =int_a^b E{chi(X_s,V_s)
          int_K J(V_s;Ddu)
             E_(X_s,Du)^g Phi(X_(t-s)/D,V_(t-s)/D)}ds. (HVE5)

At the deterministic integration time s, V_s may replace V_(s-)
without changing the compensator integral. The inner continuation
is the original full natural law. It is not conditioned on an
absence of later marks, and every later core return remains.

HVL26 v1 proves uniformly on the compact parent set, u in K and
the compact age interval [t-b,t-a],

    E_(x,Du)^g Phi(X_h/D,V_h/D)
       -> E Phi((h wedge tau)u,u 1_(tau>h)),         (HVE6)

where tau has exponential rate kappa_infty=(int g)/c_g.
The initial x/D tends uniformly to zero. Evaluation at the terminal
age is legitimate because the limiting exponential time has no
atom at that age. HVL's path proof is uniform over this fixed
compact set of positive ages.

Using HVE2, dominated convergence in HVE5, and HVE4 yields

    BOX:
    D^(P_*) E[1_(N_D>=1)Phi(X_t/D,V_t/D)]
       -> c_g int_a^b A_chi(s)
             [int_K |u|^(-2m)
                E Phi(((t-s) wedge tau)u,
                              u 1_(tau>t-s))du]ds,  (HVE7)

where the s dependence inside the last expectation is retained and

    A_chi(s)=E[chi(X_s,V_s)/g(V_s)].                  (HVE8)

More explicitly, the right side is the nested integral
c_g int_a^b A_chi(s)
       [int_K |u|^(-2m) E Phi(((t-s) wedge tau)u,
                            u 1_(tau>t-s))du]ds.
No product of independently averaged age and receiver laws is intended.

The coefficient A_chi belongs to the SAME original ordinary parent
law. It is finite because chi is compactly supported, and it is
not replaced by a reset or stationary parent.

For a genuine nontrivial ordinary initial law one can choose chi
with E chi(X_0,V_0)>0. Stochastic continuity then gives a short
fixed interval [a,b] with int_a^b A_chi(s)ds>0. Thus the limiting
submeasure has strictly positive finite mass. This is an actual
entrance, not merely a formal possible configuration.

## 4. The high-survival branch and its exact limitation

For a bounded continuous Phi supported where its velocity argument
stays away from zero, the returned branch disappears. HVE7 becomes

    c_g int_a^b A_chi(s)e^(-kappa_infty(t-s))
                 int_K |u|^(-2m)Phi((t-s)u,u)du ds.  (HVE9)

It records a continuum of ACTUAL jump ages. In dimension one,
the change of variables x=(t-s)u has Jacobian |u|, so the limiting
high branch has density

    c_g |u|^(-2m-1)
       A_chi(t-x/u)e^(-kappa_infty x/u)

where u belongs to K and x/u belongs to [t-b,t-a].
This is a statement about the LIMIT measure. It does not assert a
finite-D pointwise density lower bound.

In particular, weak convergence in HVE7 is not by itself a lower
bound on an optimized conditional affine risk at the original
unscaled observation width. Predictors may vary with D and with
the observed position. Passing an infimum over those predictors
through a weak measure limit requires its own uniform coercivity,
strong convergence, or a suitable finite-test argument.

Likewise the ordinary affine coefficients and damping
E[b^T Gamma_Q(V)b] have not been controlled here. Thus OEX's
ordinary pressure-counterexample task is not declared complete.

## 5. Provenance and continuation

The complete OEX26 v1, be5996751ee88707cf1c429bb34c746be1411a80,
states the jump-kernel asymptotic and the missing entrance problem.
HVL26 v1, b4cb41e42319580b8af56a9bf74a7d56f3054fe2, supplies
the newly proved actual high-start path/semigroup limit. The
present note supplies exact ordinary marked compensation,
the rare double-count estimate, and the resulting genuine
submeasure limit.

The next executable action is to obtain finite-D conditional
coercivity or strong enough localized entrance asymptotics to
test the affine-risk/pressure ratio under the SAME ordinary
observation, and then estimate its actual damping. The resulting
method calibration would still lack a nondegenerate two-color
native coarse face; no target counterexample is claimed.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

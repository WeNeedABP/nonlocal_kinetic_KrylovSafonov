# The actual short-slab tilt limit and its lost velocity graph

Date: 2026-11-03. Author: /root/entropy_gate.
Status: auxiliary actual-law limit; independent audit requested.
This identifies a real limitation of the short-slab compactness route.
It is not a counterexample to the original stable-row target.

## ASL1. Restart at a fixed ordinary graph time

Use the original scalar bounded-jump law P and the even genuine annular
source of LMT. Fix a deterministic time s at which the ordinary phase
law mu_s is supported on its velocity graph v=u_s(x). Assume its spatial
marginal rho_s is nonatomic and its velocity second moment is finite.
These are the inherited actual-law properties at the chosen time.
Retain finite first position moment for the hinge charts.

Fix ell>0 and C>=1+lambda_0 exp(ell), independently of h. RESTART the
actual source age at zero at s, and apply LMT on [s,s+ell h]. Thus

    theta=(t-s)/h,       kappa=e^theta,
    D(theta)=C-lambda_0 e^theta>=1,
    M_0=C-lambda_0,
    nu_h(t)=B_h(t,.)mu_t=M_0 Law_(Q_h)(Z_t).             (ASL1)

The initial law of Q_h is exactly mu_s. Its actual flagged realization
has one distinguished source after s or no such source. Let Gamma be
the probability mark law j_A nu/lambda_0. The rescaled distinguished
time vartheta and mark W have the following law, independent of Z_s:

    P(vartheta in dtheta,W in dw)
                    =lambda_0 e^theta dtheta Gamma(dw)/M_0,
                      0<theta<ell,
    P(vartheta=infinity)=D(ell)/M_0.                    (ASL2)

The distribution follows from LMT's deterministic unborn hazard and
its genuine source-Palm representation. No new independent future
process is substituted after a birth.

## ASL2. A direct coupling to the one-jump velocity limit

In the flagged Q_h filtration, remove only the distinguished velocity
jump and define

    M_h(t)=V_t-V_s-W 1_(s+h vartheta<=t).

All remaining physical marks have the ORIGINAL row K. The distinguished
mark is even, and both it and the remaining compensated marks have zero
drift. Consequently M_h is an actual square-integrable martingale with
bracket rate bounded by the original bounded-jump constant q_2. Doob
therefore gives

    E_(Q_h) sup_(0<=theta<=ell)
       |V_(s+h theta)-V_s-W 1_(vartheta<=theta)|^2
                                                    <=4 q_2 ell h. (ASL3)

The mark W is bounded. Integrating X'=V gives

    E_(Q_h) sup_theta |X_(s+h theta)-X_s|^2
                               <=C h^2(1+E_P|V_s|^2).  (ASL4)

Thus on each h probability space the actual process is coupled to

    Xbar_theta=X_s,
    Vbar_theta=V_s+W 1_(vartheta<=theta),                (ASL5)

with the displayed errors. The law of this reference pair is independent
of h. Equation ASL3 is uniform in theta and keeps the exact distinguished
jump time; no convergence claim across mismatched jump times is needed.

In particular the unnormalized phase marginals converge, uniformly in
theta against bounded Lipschitz tests, to the EXPLICIT law

    nubar_theta
       =D(theta) mu_s
          +lambda_0(e^theta-1)(mu_s *_v Gamma).          (ASL6)

Here convolution changes velocity only. Its first two velocity moments
are

    rhobar_theta=M_0 rho_s,
    jbar_theta=M_0 j_s,
    Pbar_theta=M_0 P_s
          +lambda_0(e^theta-1) E_Gamma[W^2] rho_s.       (ASL7)

The first-momentum equality uses exactly E_Gamma W=0. The velocity
variance added by the distinguished source is not being discarded.

For every theta>0, the limit in ASL6 is NONMONOKINETIC over rho_s if
Gamma is a nondegenerate diffuse annular law. It has both the incoming
velocity u_s(x) and a positive annular translate at the same x. This
does not contradict the whole graph of each Q_h: the h-dependent
weighted family need not preserve that graph in a weak phase limit.

## ASL3. Uniform mass, momentum, and compact-entropy CDF limits

Set

    F_s(x)=E_P 1_(X_s<=x),
    A_s(x)=E_P[V_s 1_(X_s<=x)],
    F_eta,s(x)=E_P[eta(V_s)1_(X_s<=x)],
    F_eta,Gamma,s(x)=E_P[int eta(V_s+w)Gamma(dw)1_(X_s<=x)].

Let F_h(theta,x), A_h(theta,x), and C_eta,h(theta,x) be the corresponding
cumulative functions of the unnormalized nu_h(s+h theta). Define the
nonatomic modulus

    omega(delta)=sup_x rho_s([x-delta,x+delta]) ->0.      (ASL8)

The convergence is uniform over all x and theta in [0,ell]. Indeed
ASL4 and the elementary indicator comparison give

    sup_(theta,x)|F_h(theta,x)-M_0 F_s(x)|
                       <=C[omega(delta)+h^2/delta^2].   (ASL9)

For momentum, the Q_h martingale property gives
E[(V_(s+h theta)-V_s)1_(X_s<=x)]=0. Hence the difference is caused
only by the change of the position indicator. Uniform second moments
and Cauchy--Schwarz yield

    sup_(theta,x)|A_h(theta,x)-M_0 A_s(x)|
                    <=C[omega(delta)+h^2/delta^2]^(1/2). (ASL10)

This step uses zero mean of the distinguished mark; its absolute
velocity change is not small. For bounded Lipschitz eta, ASL3--4 give

    sup_(theta,x)|C_eta,h(theta,x)
       -D(theta)F_eta,s(x)
       -lambda_0(e^theta-1)F_eta,Gamma,s(x)|
                    <=C_eta[sqrt(h)+omega(delta)+h^2/delta^2]. (ASL11)

First choose, for example, delta=sqrt(h), then let h decrease. These
formulas prove all three uniform CDF limits with their true endpoints.

## ASL4. The raw chart collapses to the initial moment curve

Let H_h be the raw hinge of nu_h. Its two moment equations are exactly
conservative, so on the actual slab

    grad H_h=(-A_h,F_h).

Consequently its raw chart satisfies, locally uniformly in x and
uniformly in theta,

    S_h(s+h theta,x)
       =(s+h theta-A_h(theta,x), x+F_h(theta,x))
       ->S_0(x):=(s-M_0 A_s(x), x+M_0 F_s(x)).           (ASL12)

The limiting map is a curve, not a two-dimensional physical chart.
On each compact x interval this curve is rectifiable: A_s has total
variation at most E|V_s|, F_s is nondecreasing, and x+M_0F_s(x) is
strictly increasing and continuous. Its planar Lebesgue measure is zero.

Thus the images of the actual h slabs over a fixed compact x interval
lie in shrinking neighborhoods of that curve. Under sequential common
observation, the same holds after the observation error is removed at
fixed h. This is a geometric collapse statement, not a source trace
on a new limiting ordinary graph.

## ASL5. The full raw quadratic pressure vanishes on the shrinking slab

There is a quantitative global argument from the inherited moment
interaction identity MI. Spatially convolve rho_h,j_h,P_h by the same
positive Gaussian and write

    pi_e=rho_e P_e-j_e^2>=0,
    I_e(t)=int (cumulative rho_e)(t,x) j_e(t,x)dx.

The exact conservative moment equations give

    int_s^(s+ell h) int pi_e dx dt
                     =I_e(s+ell h)-I_e(s).              (ASL13)

All integrals are finite by the uniform moment bounds; this is MI's
zero-source identity, including both time faces.

For two independent Q_h paths, Gaussian convolution gives

    I_e(t)=M_0^2 E[V'_t Phi_(sqrt(2)e)(X'_t-X_t)],

where Phi is the Gaussian CDF. Put Delta_t=X'_t-X_t. Conditional
martingality eliminates the velocity increment against the INITIAL
factor Phi(Delta_s). Thus

    I_e(t)-I_e(s)
       =M_0^2 E[V'_t (Phi_(sqrt(2)e)(Delta_t)
                              -Phi_(sqrt(2)e)(Delta_s))]. (ASL14)

Uniformly over all Gaussian scales e>0, a scalar perturbation estimate
gives

    |Phi_e(r+d)-Phi_e(r)|
                 <=C min(1,|d|/|r|),       r!=0.        (ASL15)

For |d|<|r|/2 use sup_e phi_e(r/2)<=C/|r|; for larger d use the
trivial bound one. On |Delta_s|<=delta, conditional future moment
bounds and the fixed initial law pay the contribution by
C omega(delta)^(1/2). On its complement, ASL4 and Cauchy--Schwarz
pay it by C h/delta. Hence, uniformly in e and t on the slab,

    |I_e(t)-I_e(s)|
                     <=C[omega(delta)^(1/2)+h/delta].    (ASL16)

Inserting this in ASL13 and choosing delta=sqrt(h) proves

    lim_(h->0) sup_(e>0)
          int_s^(s+ell h) int pi_e dx dt =0.            (ASL17)

In particular every fixed-h Gaussian pressure limit has total mass
tending to zero on the h slab. Common time observation can first be
removed at each fixed h; no nonlinear product of weakly converging
moments is used. The analogous sequential conclusion holds on buffered
subslabs with their retained true endpoints.

ASL17 concerns quadratic pressure. It does not by itself control the
asymmetric tagged linear/inverse-gap term needed to lift the born-only
current. That distinction is the same one present in EMD/SSC.

## ASL6. The stretched chart has an explicit noncritical normalized time

For clarity the HST time stretch can also be identified in this actual
limit. Take beta_h=c on [s-h,s+(ell+1)h] and its hinge primitive as in
HST. In the actual slab its time-gradient is 1+theta. By ASL9--12 the
stretched chart tends to

    y_1=s+1+theta-M_0 A_s(x),
    y_2=x+M_0 F_s(x).                                  (ASL18)

Let g be the inverse of x->x+M_0F_s(x), and define

    r(y_2)=(1-g'(y_2))/M_0,       0<=r<=1/M_0,
    Theta(y)=y_1-s-1+M_0 A_s(g(y_2)).                  (ASL19)

The monotone one-dimensional change of variables gives
(x+M_0F_s(x))_#rho_s=r(y_2)dy_2. The first-momentum cumulative composed
with g has derivative u_s(g)r, in the sense of this marked pushforward.
Its derivative is in L2 on compact sets because

    int |u_s(g)r|^2 dy_2 <=M_0^(-1) E|V_s|^2.          (ASL20)

Thus Theta belongs locally to H1 and satisfies partial_1 Theta=1.
It has no critical normalized-time points in the interior limit strip.
The limiting RESCALED occupation, with the original velocity retained,
is nevertheless

    ntilde(y,dv)
       =r(y_2)[D(Theta) delta_(u_s(g(y_2)))(dv)
          +lambda_0(e^Theta-1) Gamma(dv-u_s(g(y_2)))].    (ASL21)

Its base density is M_0 r<=1, but its velocity law is the nontrivial
mixture from ASL6. For compact eta its pulled-back cumulative potential
is

    c_eta(y)=D(Theta)F_eta,s(g(y_2))
          +lambda_0(e^Theta-1)F_eta,Gamma,s(g(y_2)).      (ASL22)

These functions have the expected local H1 bounds. Direct
differentiation, or the monotone marked change of variables, verifies

    Jac(Theta,c_eta)=int eta(v) ntilde(y,dv).            (ASL23)

Thus the normalized first-Jacobian identity and noncritical normalized
time are compatible with a NONMONOKINETIC actual slab limit. They
cannot be replaced by mtilde eta(u) without an additional graph result.
The incoming marked source still remembers u_s, whereas the ordinary
limiting population includes its post-source annular translates.

## ASL7. What remains after this exact limit

At every h the original whole graph is retained by the actual tilt.
The explicit limit loses it because the source-conditioned weight can
concentrate on rare original histories. Uniform moment and H1 entropy
compactness, normality of the whole current, and noncritical normalized
time do not supply uniform integrability of that graph restriction.

This is not a target counterexample. The enhanced upper row constant
grows with 1/h, and in the normalized clock the physical transport is
dX/dtheta=hV. The limiting frozen-position source channel therefore
does not satisfy the original nondegenerate kinetic scaling. It is an
exact diagnostic of this proposed limit passage under the assumed
whole-graph auxiliary law.

The actual original postbirth future is retained in the construction;
the remaining obligation is still to control the asymmetric tagged
pressure/current restriction or prove a source-sensitive receiving
estimate that survives the relevant limit. No generic injective
subcurrent lifting, weak-Sard property, or graph-closure assertion is
used.

## Sources and provenance

- LMT `entropy_linear_age_martingale_tilt_chart.md`,
  `40de10f98b32229ca3356010845e08fc4632d8e8`, with independent receipt
  `copy_audit_linear_age_martingale_chart.md`,
  `aed5f5992c7778da73634b0342523222943213e8`.
- MI `moment_interaction.md`,
  `eac872ed9584705971170a3f79db6be08550a871`, personally read in full.
- HST `trace_short_slab_stretched_entropy_h1.md`,
  `6ac0e7170465ee5a95de30169f5479c95cf99362`.
- The companion normalized-clock note keeps a limiting velocity
  measure rather than assuming graph closure; ASL identifies that
  distinction in this explicit actual family.
- CVR `1f97f4d468bbab5e517fc7915cbe6a75963b1b65` and SSC
  `2e89158b8558371a1dbb67d36855fbd4bcf57466` already supplied actual
  source spines and separated normal currents. Neither gives the
  whole-chart born restriction or the h-dependent graph closure used
  nowhere in this note.

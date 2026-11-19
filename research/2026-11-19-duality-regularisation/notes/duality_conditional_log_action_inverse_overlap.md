# Conditional log-action control yields an explicit inverse-likelihood overlap

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: abstract actual-law lemma candidate; independent audit requested.
The kinetic agent is separately checking a native global source guard
which could supply its hypotheses. This note does not assume that guard,
does not close the native parameter loop, and does not infer terminal
density. It replaces a deterministic path-action bound by a CONDITIONAL
actual-law bound and proves the required inverse moment directly.

The selector and existing preterminal likelihood construction are
`mollification_relative_sign_path_equivalence.md`, blob
`5769a666ea8dd0ae5c56fc226b76b6c9ae0417be` (RS), independently audited in
`../audits/duality_audit_relative_sign_path_equivalence.md`, blob
`d662cc0fd125bcf101d499e26033a43c634b999b`.

No general BMO reverse-Holder theorem is imported. In particular the
exponent below is exponentially small in the conditional log-action
constant; an earlier informal guess of an inverse-linear exponent is
NOT used.

## 1. A conditional action bound from one positive source field

Work on a fixed preterminal interval [0,t_*]. Let Q be the actual law
with even predictable row q, and let the deterministic reference row
b(t) have the same fixed positive lower and finite upper bounds. Assume
V is a sufficiently regular positive field with deterministic bounds

    0<m(t)<=V(t,z)<=M_*, m_*:=inf_[0,t_*] m(t)>0,
    (partial_t+L_q)V<=a(t)V+s(t),                    (L1)

where a,s>=0 are deterministic and integrable in the displayed ratios.
The same statement holds for an honestly stopped law if its source and
endpoint convention are kept; here L1 is global for simplicity.
The kinetic transport is included in partial_t by using the appropriate
forecast chart, or equivalently is included explicitly in L_q.

Assume the relative selector is

    q(t,z,w)-b(t)
      =-r_* delta_w^2 V /
                 sqrt[(delta_w^2 V)^2+e(t)^2 V(t,z)^2],
    0<e_*<=e(t)<=1.                                 (L2)

The receiving increments in delta_w are the ACTUAL kinetic marks.
Set rho_+=V(receiver+)/V(sender), rho_-=V(receiver-)/V(sender), and
Phi(r)=r-1-log r. The full jump logarithmic dissipation is

    G_V(t,z)=int q(t,z,w) Phi(rho_+)nu(dw)>=0.       (L3)

There is a structural constant C such that pointwise

    int |q-b|^2nu(dw)<=C e_*^(-2) G_V(t,z).          (L4)

To verify this, put D=rho_++rho_--2 in (-2,infinity). Concavity of
log gives

    Phi(rho_+)+Phi(rho_-)
      >=D-2log(1+D/2)>=c min(D^2,1).

The last bound follows by Taylor's formula on |D|<=1 and positivity
away from zero on the two remaining intervals. Since e_*<=1,
`min(1,D^2/e(t)^2)<=e_*^(-2)min(1,D^2)`.
Use L2, integrate, use evenness of q and nu to identify the two
receiving terms, and use the positive lower bound on q. This proves
L4 on the COMPLETE mark range.

The exact logarithmic chain rule is

    (partial_t+L_q)log V
      =[(partial_t+L_q)V]/V-G_V
      <=a(t)+s(t)/m(t)-G_V.                         (L5)

Applying optional stopping from ANY stopping time tau<=t_* gives

    E_Q[int_tau^t_* G_V(t,Z_t)dt |F_tau]
       <=log(M_*/m_*)+int_0^t_*[a+s/m]dt=:K_V.      (L6)

No future survival conditioning is used. In the smooth bounded
preterminal setting all terms follow first by annular truncation;
the nonnegative logarithmic dissipation passes by Fatou. The log
observable is bounded between deterministic finite constants.

Thus the square action of q-b has a conditional expected future
bound C e_*^(-2)K_V, uniformly at every stopping restart. Merely a
bound from the original entrance would not suffice below.

## 2. The exact inverse log likelihood under the actual law

Let P be the reference law and assume the preterminal equivalence
already constructed in RS. Write

    R_t=dP|F_t / dQ|F_t,
    r(t,w)=b(t)/q(t,Z_(t-),w).

Then R is a strictly positive true Q-martingale, R_0=1, with jump
factor r. There are structural constants 0<r_-<=r<=r_+<infinity.
The inverse likelihood has the logarithmic decomposition

    log(R_t/R_tau)
      =int_(tau,t] log r (N-qnu dt)
           -int_tau^t int [r-1-log r]qnu dt.        (L7)

On the fixed compact ratio interval, `r-1-log r<=C(r-1)^2` and
`(log r)^2<=C(r-1)^2`. Therefore L4--L6 imply

    E_Q[log(R_t_*/R_tau)|F_tau]>=-K_0,
    K_0=C e_*^(-2)K_V,                              (L8)

for every stopping time tau. The compensated logarithmic integral
is conditionally square integrable, so its expectation really is
zero. The even-row drift cancellation and the canonical kinetic
relation are those of RS; no new path law is selected here.

Only the two conditional properties

    E_Q[R_t_*/R_tau|F_tau]=1,
    E_Q[log(R_t_*/R_tau)|F_tau]>=-K_0                (L9)

and the bounded upper jump factor of R are needed for the next step.
Thus L9 can also be supplied by any sharper conditional action
estimate, including one using a retained actual curvature reserve.

## 3. Elementary conditional reverse Holder via level hitting

Define the explicit constants

    c_0=exp[-2(K_0+1)], eta=c_0/4,
    J=max(1,r_+), B=4J,
    delta=-log(1-eta)/(2log B)>0,
    C_R=2*4^delta.                                  (L10)

Then for EVERY stopping time tau<=t_*,

    E_Q[(R_t_*/R_tau)^(1+delta)|F_tau]<=C_R.         (L11)

Here is the complete argument. Set X=R_t_*/R_tau. By L9 and
`log_+ X<=X`,

    E_Q[log_- X|F_tau]<=K_0+1,
    Q(X<c_0|F_tau)<=1/2.

Doob's conditional maximal inequality for the positive martingale
R gives

    Q(sup_(tau<=t<=t_*) R_t/R_tau>=4 |F_tau)<=1/4.

The event where there is NO fourfold rise and X>=c_0 consequently
has conditional Q-probability at least 1/4. Conditional Bayes using
the terminal inverse likelihood gives

    P(no future fourfold rise of R |F_tau)>=c_0/4=eta. (L12)

Iterate the stopping times tau_0=tau and
`tau_(n+1)=inf{t>=tau_n: R_t>=4R_tau_n}`, with the value infinity
if the level is not reached before t_*. Under P, L12 implies

    P(tau_n<=t_*|F_tau)<=(1-eta)^n.                 (L13)

The upper jump factor J bounds overshoots: at the nth hit,
`R_tau_n/R_tau<=B^n`; between hits the ratio is at most 4B^n.
If N is the number of hits, it follows that

    sup_(tau<=t<=t_*) R_t/R_tau<=4 B^N.

For s=B^delta=(1-eta)^(-1/2), the tail formula and L13 give

    E_P[s^N|F_tau]
       <=1+(s-1)sum_(n>=1)s^(n-1)(1-eta)^n
       =eta/[1-s(1-eta)]
       =1+sqrt(1-eta)<=2.

Thus `E_P[(R_t_*/R_tau)^delta|F_tau]<=2*4^delta`.
One final conditional Bayes identity is exactly L11. This proof
uses no exponential-moment estimate under the wrong path measure.
It also makes the dependence explicit: delta is of order
`exp(-2K_0)/log(4J)` when K_0 is large, not of order 1/K_0.

The true-martingale property in L9 may be verified independently by
RS's finite deterministic preterminal action bound. That coarse
bound is used for existence/equivalence only; it does not enter
the improved constants in L10--L11.

## 4. Endpoint inverse moment and common-component mass

Let Q_i,P_i be two actual/reference path laws, with the same bounds
above, and let r_i be the endpoint density dQ_i^end/dP_i^end.
Conditional Jensen under Q_i gives

    int r_i^(-delta) dP_i^end
      =int r_i^(-(1+delta))dQ_i^end
      <=E_(Q_i) R_t_*^(1+delta)<=C_R.               (L14)

Suppose the two reference endpoint laws have the genuine common
component

    P_i^end>=beta_0 nu_0, i=0,1,
    nu_0 a probability, beta_0>0.                   (L15)

Then `int r_i^(-delta)dnu_0<=C_R/beta_0`.
Choose

    r_0=(beta_0/(4C_R))^(1/delta).

Each bad set {r_i<r_0} has nu_0-mass at most 1/4. On their common
complement, of mass at least 1/2, BOTH actual endpoint laws dominate
`beta_0 r_0 nu_0`. They therefore have a common component of mass

    omega_0 >= (beta_0/2)
                   [beta_0/(4C_R)]^(1/delta)>0.    (L16)

If both actual populations subsequently use the SAME feedback row,
their common transition kernel propagates this mass to the later
terminal time, whether or not the terminal law has a density. This
is the same continuation premise as RS and is not available for
separately chosen own-envelope rows.

For an honestly stopped source construction, L15 must be supplied
on the augmented endpoint including the ALIVE flag if the desired
common component is to belong to the original pre-exit laws. A
common reference phase component alone does not remove that flag.

## 5. Native interpretation and the remaining quantitative obligation

In RS's notation one may take on t<=t_*<T

    M_*=M^beta, m(t)=[S(T-t)]^beta,
    a=a_0+a_e, s=Cj+(any declared global source).

The resulting K_V contains
`beta log(M/[S(T-t_*)])` and the exact integral of `a+s/m`.
These quantities must be evaluated after the native global source
or honest stopping hypotheses have actually been supplied. An
entrance-only expectation bound on a cutoff source does not imply
the restart-uniform L6.

L16 can be much different from RS's deterministic-square-action
certificate, because it depends on conditional ACTUAL log-action.
It is still a potentially very small number: the reciprocal exponent
is exponential in K_0. No source/retention loss is proved smaller
than this mass here, and no parameter loop is declared closed.

The next executable use is to insert the exact guarded focusing
source constants into K_V, compare L16 with the SAME union-row
colour losses, and improve that comparison only by a proved
conditional estimate. The full source, receiving and terminal
identities remain unchanged.

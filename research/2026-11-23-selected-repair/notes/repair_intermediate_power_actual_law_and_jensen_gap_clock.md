# Intermediate powers: an actual-law interface and a true positive-gap clock

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IPJ37**.
Status: proved fixed-stage law interface, full-mark baseline ledger and
uniform-parameter frozen-height Jensen-gap estimate; independent audit
requested. The complete shared-receiver/copy comparison remains open.

## 1. Exact sources and parameter scope

Read in full IPF35
`70e26e371c0f9e102cdb6995ff78046a0bc8a26f` and its audit
`e6c6f608ad3b0cdbf485434f654274cbfa738f37`; MPB35
`4e437d99318afbef62b53d73116b5ac553331a01`; EFS35
`f2666506fbfa5da5452349a1b9bd1f551245c013` and its audit
`5d82b07fca7a939065f5ade320ab3c9e2649c60f`; and SNC35
`fb5d5674a96b778e0dcd54c32e63c3d73dc2d692`.
The SLO/HSL actual-law construction and its positive feature-mass
regularization are those recorded in HSL37
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5` and its independent
audit `5bb9e6ad83dddf869c5579cc4162cdb3a7a9b043`.

Fix r>1, c>r, c>=2, 0<p<1/2, and

    k=r+(c-r)/p,        kp>=1.

Thus c is FIXED when p decreases and k increases. In particular
c-r>=1 guarantees the source condition for all these p. Work on
one classical cap stage with the actual unshifted fields

    u_i=1-f_i/H in [0,1],    u_0 u_1=0,
    A_q u_i>=-C_s/H+(delta/H)J_i,
    A_q u_i>=0 where u_i=0,                0<delta<=a.        (J1)

Here q=a+r_E 1_E is one common source-feasible phase row,
0<=r_E<=Q; C_s includes the declared finite-stage source slack.
There is no discarded future buffer. The present power objective
uses J1's actual scalar source debit, as IPF does.

For a common phase Gaussian K, let

    b=u_0^r+u_1^r,       w_c=u_0^c+u_1^c,
    P_r=K(b mu),         a_i=K(u_i^k mu),
    N_K=int sum_i P_r^(1-p)a_i^p,
    U_c=int w_c dmu,     Z_K=N_K-U_c>=0.                      (J2)

The weighted base P_r is retained in every formula. It is not
replaced by K mu, except as a proved upper bound in the scalar
source estimate. The mass of mu is M.

## 2. The actual old-Euler loss is nonnegative and integrates to Z

At a positive observed slot vector set

    R_i=P_r^(1-p)a_i^p,
    T_*=(1-p)(R_0+R_1)/P_r,    T_i=p R_i/a_i.

The function F(P,a_0,a_1)=sum_i P^(1-p)a_i^p is concave and
one-homogeneous. At a disjoint source vector
(b(z),u_0(z)^k,u_1(z)^k), its value is exactly w_c(z), by
c=r(1-p)+kp. The supporting-hyperplane inequality consequently gives

    L_K(z,y)=b(z)T_*(y)+sum_i u_i(z)^k T_i(y)-w_c(z)>=0.    (J3)

Euler homogeneity at the observed vector gives the exact identity

    C_K(z)=int K(y-z)L_K(z,y)dy>=0,
    int C_K(z)dmu(z)=Z_K.                                    (J4)

This is an old-decision source loss, not a replacement of the
posterior by a source-dependent measure. T_i need not be bounded
uniformly in a rare posterior, and no such bound was used in J3.

## 3. A full-mark leading clock with no unobserved baseline

Let phi_j=K^*T_j, and let L_t w be the actual physical phase mark
in the fixed terminal/free chart. Put kappa=||Gamma^(-1/2)L_t||.
The frozen-height leading coefficient is

    D_K(z,w)=b(z) delta_w^2 phi_*(z)
                         +sum_i u_i(z)^k delta_w^2 phi_i(z).

Since a paired Gaussian increment has integral zero, the source-only
w_c(z) can be subtracted exactly. Hence

    D_K(z,w)=int delta_(L_t w)^2 K(y-z)L_K(z,y)dy.             (J5)

For every own noise e and every mark,

    K(e-L_t w)+K(e+L_t w)
                       >=2 exp(-kappa^2|w|^2/2)K(e).

By J3 this implies the pointwise negative-part estimate

    [D_K(z,w)]_-
                 <=2[1-exp(-kappa^2|w|^2/2)]C_K(z).

The COMPLETE stable integral therefore satisfies

    int [D_K(z,w)]_-nu(dw)/2
                                <=C_(d,sigma) kappa^sigma C_K(z).  (J6)

The constant is independent of p,k,r,c and the actual posterior.
Thus any multiplier 0<=r_E(z,w)<=Q costs at most
C Q kappa^sigma Z_K after integration in mu. The estimate includes
all large marks. It has no term proportional to U_c or N_K alone.

For an independent revealed Poisson covariance, averaging is done
BEFORE the actual row optimization. Convexity of the negative part
allows J6 to be averaged without moving the selector inside that
average. Globally Z_K is increasing under a common added Gaussian
covariance, since F is concave/homogeneous and U_c has no covariance
dependence. Meanwhile kappa^sigma is decreasing. Poisson association
therefore gives

    int int [E_N D_K(z,w)]_-dm dmu
              <=C E_N[kappa_N^sigma Z_K]
              <=C E_N[kappa_N^sigma] E_N Z_K.                (J7)

For the true capped CFC/RTO law with fixed observer intensity c_obs>0,

    E kappa_N^sigma<=C(c_obs)/tau,       tau=T-t.

Adding a fixed positive covariance floor only improves this bound.
No monotonicity of the individual source loss C_K(z) is asserted.

The elementary two-window Laplace proof also makes the small-intensity
dependence visible: for a truncated beta-stable mass S, beta=sigma/2,

    E exp(-lambda S)<=exp(C c_obs-c c_obs lambda^beta),
    E S^(-beta)<=C exp(C c_obs)/c_obs.

The two-window bound for the normalized inverse clock is dominated by
C(S_1^(-beta)+S_2^(-beta)). Thus on 0<c_obs<=c_max one may take
C(c_obs)<=C/c_obs. In particular c_obs of order p changes J7's
calendar coefficient to O(1/p); J6 supplies no compensating p factor.

## 4. The fixed-c baseline has a paid ALL-MARK perturbation

Define the full power Bregman births

    B_(c,i)^q=int q(z,w)[u_i'^c-u_i^c
                       -c u_i^(c-1)(u_i'-u_i)]nu(dw)>=0.

MPB, on THIS same source-feasible actual law, gives

    int_0^T int [sum_i B_(c,i)^q
           +(c delta/H)sum_i u_i^(c-1)J_i]dmu dt
                          <=epsilon_0+c C_s M T/H=:E_c,     (J8)

where U_c(0)>=M-epsilon_0. It also gives
Var U_c<=epsilon_0+2c C_s M T/H.

There is a useful stronger conclusion for raw optimization. Let

    A_c(z,w)=delta_w^2 w_c(z),
    J_c(z)=int |A_c(z,w)|nu(dw)/2.

Pair the power chain rule BEFORE taking an absolute value:

    J_c<= (c/H)sum_i u_i^(c-1)J_i+sum_i B_(c,i)^1.

Since q>=a>=delta, B^1<=B^q/a. Thus J8 proves

    int_0^T int J_c dmu dt<=E_c/delta.                       (J9)

No weighted posterior action is inferred from this unweighted ledger.
It is precisely the full receiving curvature of the source-only
baseline that occurs when the raw objective changes from N to Z.

For completeness, A_q w_c>=-c C_s/H pointwise, and
int int A_q w_c=U_c(T)-U_c(0)<=epsilon_0. Hence

    int int |A_q w_c|<=epsilon_0+2c C_s M T/H,
    int int |Y w_c|<=epsilon_0+2c C_s M T/H+b E_c/delta.      (J10)

These are full material and all-mark bounds at fixed c. They are
uniform in p and k. They retain epsilon_0 and actual source duration.

## 5. A Z optimizer is an N near-optimizer on its OWN actual prior

Let A_N be the covariance-averaged raw second difference of the N
Euler backprojection, and A_Z=A_N-A_c. Both use the SAME actual
prior and the same source-feasible set

    F_z={0<=r<=Q: int_E r d dm<=c_z},
    d=delta_w^2 f_i

at an active cap. Let r_Z maximize A_Z over F_z. For every r in F_z,

    int_E r_Z A_N dm
       >=int_E r A_N dm-Q int_E |A_c|dm.                    (J11)

Indeed the A_Z optimality inequality is exact, and |r_Z-r|<=Q.
Taking the supremum in r, then integrating on the actual history,
shows a total raw-value deficit at most Q E_c/delta. No equality
between the N-optimal and Z-optimal laws is asserted.

Conversely an N optimizer is a Z near-optimizer with the same
bound. Either direction is a comparison on the law that was
actually constructed. It does not allow an estimate proved only
on a different optimizer's history to be transferred silently.

The exact unshifted complete-current bookkeeping can be written as

    Z'=int[-p_N Y f_i+int_all (a+r_Z 1_E)A_N dm]dmu
                         -Copy N-U_c',

    p_N=[r u_i^(r-1)phibar_*+k u_i^(k-1)phibar_i]/H>=0.       (J12)

Inactive time derivatives vanish; their receiving births remain
inside A_N. After using the actual source constraint, J12 contains
the IPF shared receiving expression, its positive delta J reserve,
the scalar source debit, the literal observer copy, and the paid
measure -dU_c. The scalar source satisfies the exact IPF estimate

    int p_N dmu<=2cM/H,                                    (J13)

because kp>=1. Pointwise p_N and individual Euler backprojections
are not claimed uniform in p,k or the posterior.

J11 can be inserted into J12 when an N-raw comparison is useful,
but its baseline error must then be retained in addition to the
actual -dU_c term. Alternatively use the exact Z raw variation
throughout and do not add J11's comparison error unnecessarily.

## 6. A clean finite-stage construction with the literal copy retained

For a deterministic positive Gaussian on a closed positive-age band,
the usual regularized SLO construction is directly available. For a
revealed RTO observer, use instead

    Gamma_N^epsilon(t)=Gamma_N(t)+epsilon I,

with I fixed in the FIXED terminal/free coordinate chart and
epsilon>0. It retains every actual future Poisson variance mark.
Since the added matrix is calendar-constant in that chart, it adds
NO boundary-copy term. The literal copy still adds/removes only
the original boundary variance marks, with the true changed decision.

At a fixed classical cap stage all active feature supports lie in
one compact phase set. Native own-height bounds E_i f_i<=M_i imply,
for any theta in (0,1),

    int u_i^k dmu>=w_i (1-theta)^k[1-M_i/(theta H)].          (J14)

Thus H>=4 max M_i and theta=1/2 give a positive band
int u_i^k dmu>=w_i 2^(-k-1), uniform over the actual source-feasible
histories. If H>=2k max M_i, the sharper Bernoulli bound gives
w_i/2, but this stronger ordering is NOT required for existence.

For covariance Gamma>=epsilon I and feature masses in J14, the
Gaussian ratio bound on the compact active support implies finite,
jointly continuous Euler backprojections. A crude bound has size

    C p(M/m_i)^(1-p) exp(C R_stage^2/epsilon).

It is intentionally NOT uniform in epsilon, k, or the classical
support radius. It is enough for fixed-stage SLO existence and
continuity, and is uniform over the retained covariance realization.

To define trial-prior optimizers even outside this positive band,
choose one fixed compactly supported source probability nu_ref and
put rho_Gamma=K_Gamma*nu_ref. Regularize the two colored observed
slots by zeta rho_Gamma and the base by 2zeta rho_Gamma. Thus the
regularizing density uses the SAME covariance as its slots; an
unrelated fixed output Gaussian would not give the required uniform
tail ratio when Gamma is unbounded. Use
the regularized raw objective and the original source constraints
in SLO. The actual own-height estimate J14 is unaffected. At fixed
epsilon, let zeta decrease to zero on that actual positive band;
the positive-band continuity/value-gap argument of HSL gives an
actual source-feasible optimizer for the epsilon-floor Z objective.
Lagged constructions evaluate the current-time fields in the trial
objective, as in HSL; the source test is not frozen at the old time.

All observer averaging occurs before this optimization. The usual
strict reference and headroom constants depend on the declared
row/source boxes, not on p. This does not make the Euler-test or
law-construction continuity constants uniform in p.

No unregularized RTO raw optimizer is inferred merely from CFC's
polynomial inverse moments. If needed, one can retain epsilon>0
through a strict contradiction at a positive fine age: choose the
age and then epsilon small enough for its explicit covariance
contribution to the fine face. This finite-floor law is already an
honest actual law. Any claim about an epsilon-to-zero limiting raw
optimizer would require a separate argument and is not used here.

## 7. What this does and does not complete

J6--J7 are a genuine relative estimate for the POSITIVE Jensen gap,
uniform in p and k at a fixed observer intensity. J8--J11 show that
the fixed-c baseline costs O(1/H) in both calendar variation and
the raw all-mark optimization, on the same actual history. Section 6
supplies a legal finite-floor observation/optimizer interface without
discarding the literal covariance copy.

The full IPF receiving expression is not only its frozen-height
leading term D_K. Its shared receiver, the upper cap, the complete
paired curvature reserve and the physical/copy allocation still have
to be compared to J6. This note does NOT infer such a comparison
from the local Fisher calibration or from a positive gap alone.

In particular no small p factor is proved in J6. If a later argument
requires observer intensity of order p, the explicit 1/c_obs factor
in J7 must be retained. A uniform finite-mark shared-receiver reserve
could instead permit a fixed observer intensity, but that is a
separate current theorem, presently under investigation.

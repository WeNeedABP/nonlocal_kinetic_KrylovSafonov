# Independent audit of the additive coefficient-risk criterion

Date: 2026-11-09 UTC. Auditor: /root/paired_trace.

Candidate: `../notes/coefficient_risk_potential_and_mark_diagonal.md`
(CRP), frozen blob `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5`.

Disposition: **NO_GAP_FOUND in the stated conditional criterion and
auxiliary identities. No potential satisfying the native criterion has
been constructed.**

I read the complete candidate and the complete frozen OSW and VSW sources,
and checked their hashes:

- OSW, `original_law_two_source_student_ledger.md`,
  `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`;
- VSW, `vanishing_weight_student_native_ledger.md`,
  `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`.

The positive Pearson channel and PSR receiving representation were
previously reconstructed in my own source note; they are inputs here,
not new conclusions of this audit. I discussed the frozen-label
weighted-risk identity and its mark-diagonal limitation with the CRP
author before the candidate was frozen. The verification below is an
independent algebraic reconstruction of the complete submitted text;
this prior discussion is disclosed rather than treated as an
author-independent discovery of the identity.

## 1. Addition has the correct sign and the necessary endpoint control

Write the inherited original-law inequality as

    dR <= T_hat d tau-C_p d tau+h R d tau+dN,

with C_p>=0. VSW25 explicitly has

    h=g+C a/tau+a'>=0,

and its integral is finite. Thus there is no sign assumption missing
when CRP replaces R by S=R+Q on the right side. If a later version uses
a signed integrable h, its positive part must instead be used there.

The assumed inequality

    T_hat d tau <= -dQ+b R d tau+dE

therefore gives, in signed-measure sense at every positive floor,

    dS <= (h+b)S d tau+dN+dE,
    R<=S<=(1+C_Q)R.

For a locally BV representative with the stated endpoint traces, the
integrating-factor inequality against nonnegative error measures gives
exactly CRP7. Including the endpoint atoms in those error measures is a
valid upper bound. No differentiation of Q/R and no smallness of C_Q is
required. The coefficient C_Q must be uniform in alpha and the floor;
this is expressly required in the candidate.

The order of limits is also valid. For fixed alpha, the common continuous
field evaluated at the actual phase is a bounded estimator whose two
observation errors vanish at the actual moving fine face. VSW27 and
OSW4 consequently give the averaged fine limit of R. The endpoint
bound Q<=C_Q R then gives the fine limit of S, even if Q has no separate
regularity at tau=0. After averaging the nonnegative error measures in
L, Gronwall yields an O(D_alpha(3)) coarse risk. Only afterwards is
alpha sent to zero. This contradicts the structural positive coarse
floor for a putative sharp native family. Both bounds concern the same
unchanged physical law of OSW, with the same initial tag and live field.

Measurability in L and the actual coarse and fine traces are part of the
criterion, not consequences of an arbitrary pointwise potential bound.
The statement properly retains these requirements.

## 2. The weighted-risk identity, including its receiving refit

Let A_K and A_FK be the observed densities weighted by K and FK. The
common finite-channel flow gives P'=G-P and (Pu)'=G_F-Pu. Therefore

    u'=(G_F-uG)/P.

For the weighted squared risk,

    Q_K=E[K F^2]-2 int u A_FK+int u^2 A_K.

At a fixed predictor, the generator changes this expression by -T_K:

    K[(F-u(z+w))^2-(F-u(z))^2]
       =-K[2(F-u(z))Delta_w u-(Delta_w u)^2].

The predictor derivative is

    -2 int [A_FK-u A_K]u'
      =-2 int Cov(F,K|O)[G_F-uG].

This reproduces CRP12 with its displayed signs and with no omitted
factor P. The posterior covariance in the final integral is an
ordinary conditional covariance; the factor P has canceled against
the denominator of u'. It is not a forward-invariant weighted label
covariance and has no prescribed sign.

The claimed refit estimate can be checked without an unexplained
change of receiving measure. Put beta=G_F/G and

    D=E int Gamma(w)[u(O+w)-u(O)]^2 dw.

The receiving prediction-error decomposition gives

    int G(beta-u)^2 <= D.

For a binary label it also gives

    int G[beta(1-beta)+(beta-u)^2]=r+D.

Since s(1-s) is 1-Lipschitz on [0,1],

    u^2(1-u)^2 <=2(beta-u)^2+2 beta(1-beta).

Consequently int G u^2(1-u)^2<=2(r+D). Combined with
|Cov(F,K|O)|<=2M u(1-u), Cauchy--Schwarz proves CRP13.
For a bounded non-binary F, a one-time Bernoulli completion with
conditional success probability F leaves u and the covariance with K
unchanged and increases the risk by a_F=E F(1-F). This proves the stated
r+D+a_F variant. It is an auxiliary algebraic completion and does not
create a new conserved physical label.

Bounded labels and a finite probability channel justify the auxiliary
derivatives, after the positive observation/localization stipulated in
the source. These arguments do not differentiate a rough physical row.

## 3. The proposed potential does not yet produce the physical diagonal

The candidate correctly distinguishes a fixed latent K from the
receiving coefficient eta_y(z,w). With K fixed at an independent mark
w_0, a common Gamma flow differentiates an integral involving w_0 and
another mark w. That double-mark expression is not the physical
diagonal eta_y(z,w)Delta_w u. Integrating w_0 cannot identify the two.

Using the two-point channel at each fixed even mark identifies the
desired current at the initial auxiliary parameter, but the resulting
observation population depends on that mark. Moreover, freezing
K=eta_y(z,w) at that initial input holds its initial z fixed as a latent
variable; it does not automatically update it to the later observed z.
The candidate only claims the initial-parameter match and explicitly
leaves the common native population and parameter work unresolved.

Thus the bound 0<=Q_K<=M r supplies the right size and fine trace for a
candidate type, but it does not imply CRP4. In particular, Young's
inequality on the genuine refit leaves a risk clock, which can diverge
at the actual native source rate. No such divergence is hidden in the
conditional theorem or declared paid in the candidate.

## 4. Original-law parameter dependence and the four faces

OSW fixes mu_t for every copy horizon. Its deterministic channel split
is an instantaneous identity of the original physical compensator.
It preserves the linear coefficient covariance, but it does not freeze
the receiving coefficient, normalized Gamma_H weight, or residual row
inside a subsequently differentiated potential.

For Q_L(tau)=Q(L-tau,tau), the chain rule is

    d_tau Q_L=-D Q,   D=partial_t-partial_tau.

Thus the sufficient current bound has the +DQ sign on a rectangle.
Integrating DQ over the rectangle gives the two physical-time faces
minus the difference of the two copy-time faces, exactly as CRP14.
On the L=t+tau parallelogram, D is tangent to the L sides. This explains
the moving fine/coarse faces used in the proof and does not delete the
physical-time faces on a different domain.

All observation-scale, mark-weight, receiving-coefficient, residual-row
and physical-time derivatives of a proposed Q remain obligations. The
conditional theorem would close the native contradiction if they can
be organized into CRP4 with its stated finite errors. CRP itself does
not establish that estimate or resolve the repository target.

# Every scalar cap weight retains a non-Osgood anchor-information cost

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **SAO**, version 2 (absolute-continuity scope clarified).
Status: written auxiliary method obstruction; independent audit requested.
Scope: exact one-dimensional true-anchor observation geometry, at a fixed
physical-time slice. The examples below are not a GSL native sequence,
not a family of target solutions, and not a refutation of LBE15 under
all its native hypotheses.

## 1. Question and result

CSL v1 isolated the upper-anchor information debit after making the
collision and conditional-shear currents small. CAP and EAW checked
particular scalar reweightings and retained their terminal terms. This
note rules out a whole proposed repair: estimating that debit by an
Osgood modulus of live Bayes entropy using only the scalar anchor
profile and the exact observation geometry.

Fix a remaining horizon equal to one, a positive deterministic shear
e=1, and a nondecreasing cap profile

    w in AC([0,1]),   w(0)=0,   w(y)>0 for y>0.        (SAO1)

Here w'>=0 almost everywhere and w' is integrable. A C1 profile is
an allowed special case; allowing absolute continuity also includes
the sublinear powers used below. Every derivative of w and every
integration-by-parts formula is interpreted in this ordinary weak
sense.

The true anchor weight is w(B-T), and the remaining age is tau=T-r.
For any two finite nonnegative spatial measures mu_0,mu_1, define

    g_i(y)=int_0^1 w(1-tau) mu_i(d(y+tau)) d tau,
    K_i(y)=int_0^1 w'(1-tau) mu_i(d(y+tau)) d tau.    (SAO2)

These expressions mean convolution of measures with the displayed
one-sided L1 kernels. They have ordinary densities. K is precisely
the positive upper-anchor vector in the integration-by-parts identity;
it is not an invented killing rate.

Use the same clipped perspective entropy as LBE:

    phi_eta(p)=H(eta+(1-2eta)p)-H(eta),  0<eta<=1/4,
    Phi_eta(z)=m phi_eta(z_0/m),  m=z_0+z_1,
    gamma_i(p)=partial_(z_i) Phi_eta(z),
    R_eta(mu)=int Phi_eta(g_0,g_1)dy,
    A_eta(mu)=sum_i int K_i(y) gamma_i(p(y))dy.       (SAO3)

The scores are bounded, nonnegative, and vanish for the occupied
coordinate of a pure posterior. Set

    c_eta=log 2-H(eta)>0,
    C_eta=(1-2eta)log((1-eta)/eta)>0,
    W(a)=int_0^a w(u)du.                            (SAO4)

For every 0<a<=1/2 there are probability measures mu_0,mu_1 such that

    c_eta W(a) <= R_eta <= C_eta W(a),
    A_eta >= c_eta w(a).                            (SAO5)

Consequently no nondecreasing continuous modulus Psi with Psi(0)=0 and

    int_(0+) du/Psi(u)=infinity                      (SAO6)

can satisfy A_eta<=Psi(R_eta) uniformly over these observations. The
same conclusion holds if one restricts the spatial measures to smooth
compactly supported probability densities and allows smooth compact
shear densities arbitrarily concentrated near e=1.

In particular, no uniform linear bound A_eta<=C R_eta follows from
the anchor geometry. This is stronger than the one-point posterior
algebra in LBE13, but it retains the important scope distinction:
native dynamics may impose additional constraints which these
snapshot examples do not satisfy.

## 2. Exact two-color construction

Take

    mu_0=delta_0,       mu_1=delta_(1-a).

Color zero's live density is w(1+y) on -1<y<0; color one's is
w(a+y) on -a<y<1-a. Their common support is exactly (-a,0).
Writing u=y+a in that interval gives

    g_0(y)=w(1-a+u),       g_1(y)=w(u),   0<u<a.    (SAO7)

Since a<=1/2 and w is nondecreasing, g_1<=g_0. Outside this overlap,
the posterior is pure and Phi_eta=0. On the overlap the color-one
posterior is at most 1/2. Its score therefore obeys

    gamma_1(p)>=gamma_1(1/2)=c_eta.

Euler's homogeneous identity gives Phi_eta(g)>=g_1 gamma_1>=c_eta g_1.
The supporting plane at the pure color-zero axis gives the other
bound:

    Phi_eta(g_0,g_1)<=C_eta g_1.                    (SAO8)

Indeed the occupied score is zero and the opposite score equals
C_eta at that axis. Integrating SAO8 proves the two entropy bounds
in SAO5.

On the same overlap, K_1(y)=w'(u). Every score and every K_i is
nonnegative. Hence

    A_eta>=int_0^a w'(u) gamma_1(p(u))du
           >=c_eta [w(a)-w(0)]=c_eta w(a),          (SAO9)

which proves the claimed debit.

The original two spatial supports are disjoint. The true zero-offset
exit vector, w(1)mu_i, has zero OWN Bayes entropy. Thus exact fine
classification at the true anchor does not invalidate this example.
A statement about the exit vector's own entropy is not an estimate
of its score against the live posterior.

For atomic spatial measures the exit vector is singular and an
entropy chain must retain its correct BV jump trace. No chain rule
against an arbitrarily chosen pointwise live representative is used
in SAO5. The smooth realization in the next section removes this
trace ambiguity when one wants the full exit-score identity.

## 3. Smooth profiles, true exits, and a genuine Bayes-prior defect

Convolve each spatial measure with the same nonnegative compactly
supported smooth approximate identity rho_epsilon. Then

    g_i^epsilon=g_i*rho_epsilon,
    K_i^epsilon=K_i*rho_epsilon.

Both converge in L1 to their respective limits. The bounded entropy
scores make Phi_eta globally Lipschitz on the nonnegative cone in
the l1 norm, so R_eta^epsilon->R_eta.

The cap score also converges. Split its difference into the L1
difference of K times a bounded score, and the integral of fixed K
times the difference of scores. The latter tends to zero by dominated
convergence: the approximate identities give pointwise convergence
almost everywhere; scores are continuous wherever g_0+g_1>0; and
K_0+K_1=0 almost everywhere on the zero set of g_0+g_1. The last fact
follows from w>0 on (0,1) and the explicit support formulas. Thus

    A_eta^epsilon -> A_eta.                        (SAO10)

Choose epsilon small enough that the original spatial supports remain
disjoint. Their true exit vectors still have zero own entropy.

For these smooth spatial densities the exact identity is

    partial_y g_i=K_i-l_i,      l_i=w(1)mu_i.       (SAO11)

There are no singular posterior traces: g_i is smooth, K_i,l_i are
ordinary L1 densities, and g_i has L1 derivative. The homogeneous
entropy chain, integrated on the real line, gives

    sum_i int gamma_i(p)partial_y g_i=0,
    A_eta=sum_i int l_i gamma_i(p).                 (SAO12)

The right side is the exit score against the LIVE posterior. Since
the exit vector's own entropy is zero, SAO12 is exactly its nonnegative
exit-versus-live Bregman defect. Therefore the smooth examples also
have

    B_exit,eta=A_eta,
    B_exit,eta/R_eta -> infinity as a->0             (SAO13)

along suitably narrow spatial mollifications: w(a)/W(a)>=1/a.

To obtain ordinary full-phase densities, attach the same smooth compact
velocity density to both original colors. With e=1, the displayed
spatial vectors simply acquire the common factor phi(z-1), which
preserves their integrated entropies and cap scores by homogeneity.
Replace delta_1 in the auxiliary shear by a smooth compact probability
density supported near one. At each fixed smooth spatial stage, the
resulting g,K,l converge in L1 as that shear width tends to zero.
The same bounded-score argument applies. The exit colors remain
spatially disjoint, hence their own entropy remains exactly zero.
All these realizations keep the actual true anchor; no positive-offset
terminal surrogate is substituted.

When e is not exactly constant there is the usual conditional-shear
flux in place of the first identity in SAO12. It tends to zero in
the just-described concentration limit. The impossibility result
does not assume that it vanishes exactly for a nonconstant shear.

## 4. Why every candidate uniform modulus is non-Osgood

Suppose a nondecreasing continuous Psi satisfies the proposed bound
for all smooth realizations. Passing to the preceding limits gives
the same bound for SAO7. By SAO5 and monotonicity,

    Psi(C_eta W(a)) >= Psi(R_eta) >= A_eta
                                      >=c_eta w(a).            (SAO14)

Since W'=w>0 on (0,1/2], the change of variable u=C_eta W(a) yields

    int_0^(C_eta W(a0)) du/Psi(u)
       =int_0^a0 [C_eta w(a)/Psi(C_eta W(a))] da
       <=(C_eta/c_eta)a0 < infinity               (SAO15)

for every a0<=1/2. This contradicts SAO6. Fixed multiplicative
constants in the proposed inequality or in its entropy argument do
not change the conclusion; they are absorbed in SAO14--15.

No physical coefficient, collision estimate, or native small-work
budget was used in this obstruction. That is precisely its scope.
It excludes anchor-only Osgood closure, not a bound obtained from
additional native dynamic information.

## 5. The scalar hazard estimate is sharp for log-concave profiles

There is also an exact scalar optimization behind this boundary
cost. Assume in addition that h(y)=w'(y)/w(y) is nonincreasing.
For any measurable score 0<=S<=1 and prescribed mass

    m=int_0^1 w(y)S(y)dy,   0<m<W(1),

let a=W^(-1)(m). Then

    int_0^1 w'(y)S(y)dy <= w(a).                   (SAO16)

Equality holds for S=1_(0,a). To prove this, subtract that indicator
and write dnu=w(y)dy. The two scores have equal nu mass. Therefore

    int h(S-1_(0,a))dnu
      =int [h-h(a)](S-1_(0,a))dnu <=0.

The last inequality holds on each side of a separately. This proves
SAO16 with the exact modulus

    Psi_w(m)=w(W^(-1)(m)),
    int_0^(W(a0)) dm/Psi_w(m)=a0.                  (SAO17)

Thus the failure of the Osgood integral is an exact finite-horizon
feature, not an artifact of a loose Holder inequality.

For w(y)=y^p, p>0, the optimal scalar modulus is

    Psi_w(m)=((p+1)m)^(p/(p+1)).

For the infinitely flat profile w(y)=exp(-y^(-b)), b>0, elementary
l'Hopital comparison gives

    W(a) ~ a^(b+1) w(a)/b,
    Psi_w(m) ~ b m [log(1/m)]^(1+1/b).

Its logarithmic correction remains on the integrable side of the
Osgood threshold. SAO15 applies without requiring these asymptotic
formulas or monotonicity of the hazard.

## 6. Consequence for the current native route

The inherited LBE15 estimate could still follow from the genuine
native Bellman work, the actual source chronology, and the physical
kinetic process. SAO does not test that complete premise. It does
show that neither exact terminal classification, scalar cap
regularization, nor the auxiliary observation geometry supplies the
needed estimate on its own.

The next useful estimate must use a piece of native information
that the two-atom snapshots lack: for example a quantitative
restriction on how the color-position measures can approach the
narrow overlap geometry while retaining the actual full-mark work
budget. Replacing the power/exponential cap by another scalar
profile, even one flat to every order, does not remove that task.

## Sources inspected and scope bindings

- LBE v1, research/2026-11-16-continuation/notes/native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md,
  blob be9aeab9a924aa015c31f7709c6ef603f539b709, especially LBE2--4,
  LBE10--15; matching audit c96ac291013811dfeb7076f14c4ac6759205a18e.
- CSL v1, research/2026-11-16-continuation/notes/native_compact_shear_same_law_and_anchor_information_reduction.md,
  blob 11ad258fdecac3be69c822fb36ec92fced6251de, especially CSL15--21;
  matching audit 552d0e3277511846495aabcaa6e1d91315b16822.
- CAP v1, research/2026-11-16-continuation/notes/native_convex_age_profiles_and_residual_shear_flux.md,
  blob 3cc6a19cd1c4e4781da03a492b925853fb9af1dd, especially CAP9--13.
- EAW26 v1, research/2026-11-16-continuation/notes/exponential_anchor_weights_and_terminal_amplification.md,
  blob cfef6439df0e42b31a5658119e82f53656ee3f51.

The displayed estimates are derived directly here. No external
regularity theorem or numerical certificate is used.

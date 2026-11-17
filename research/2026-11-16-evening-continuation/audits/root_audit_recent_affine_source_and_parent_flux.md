# Root audit of recent zero-ridge regression and the surviving parent flux

Date: 2026-11-17 UTC. Reviewer: /root.
Frozen target: RPS26 v1,
notes/challenge_recent_affine_source_correction_and_parent_flux.md,
blob bca258a682fed7d41472e77654f7ca06d38ce27c.
Verdict: NO_GAP_FOUND in the stated immutable-label recent-law scope,
with the separate live-label value comparison exactly as qualified.

Root read the complete candidate and reconstructed its formulas.
The full RPO proof/audits, inherited NML and RMP, and the prior OPJ
ledger had already been read. This is a written internal audit,
not formal verification or outside expert certification.

## 1. Exact raw source and direct moment refinement

The signs follow from -r_mu'=T_mu and
-r_nu'=T_nu+S_h. Their difference gives
S_h=T_mu-e_h'-T_nu. The old-parent current is unchanged.

For sigma>1/2, d<r<d+2sigma-1 permits the young-leg moment r+1.
The full Dynkin generator of K(y-X) beta(V) contains
-V dot grad K beta and K L_Q beta. The first costs the single
extra velocity power, and the second uses bounded L_Q beta.
The product birth centers beta. For the centered beta-square
matrix the same calculation applies. A spatial derivative
adds one kernel derivative, not any derivative of the row.

At age a_0=2h log(1/h), the old-age weight is h^2. The actual
Student output floor pays its posterior amplification by
epsilon^(-r). This gives xi in RPS5, then the derivative bound
C xi/epsilon by differentiating the exact numerator/denominator.
The color estimates retain their original masses and the seed.
The derivative of a mixed-color covariance includes the
posterior derivative times a DIFFERENCE of the two feature
moments; that difference is O(xi), so the displayed gradient
bound remains valid.

## 2. Coercivity and its limited live-label transfer

For immutable I, c=l(mu_1-mu_0), l=u(1-u).
The every-output feature Gram lower bound gives
|b|<=C xi l. Its differentiated inverse and the score bound
give |grad b|<=C xi l/epsilon. Thus
H=int m c^T Sigma_beta^(-1)c<=C xi^2 int m l,
and R_beta=r_nu-H has the stated uniform recent-prior floor.

For a bounded live U, the centered-feature projection is a
positive contraction quadratic form. H(U-I)<=E|U-I|^2<=delta,
so H(U)<=2H(I)+2delta. Projection contraction also gives
r_X(I)<=2r_X(U)+2delta. These are sufficient for RPS11,
with a changed structural constant. They do not transfer
a differentiated current automatically.

## 3. Full literal source and exact small correction

At the product source, beta is independent of (X,I), with
mean zero and covariance C_beta. The current predictor has
conditional incoming loss
v(1-v)+(v-u+b dot A)^2+b^T C_beta b.
Subtracting its complete source from the raw source gives
exactly RPS13, including the unsigned cross term and -H/h.

Both ordinary and recent color output densities have the
same mass-homogeneous Student lower/upper tails. Hence
R<=C epsilon^(-r)m. With |A|<=C xi, |b|<=C xi l,
|v-u|<=1 and l^2<=l, every term of RPS13 is bounded by
C xi^2 r_nu/(h epsilon^r). At h=epsilon^a, a>r+2,
the two squared contributions are
epsilon^(a-r-2) log^2(1/epsilon) and epsilon^(3a-3r).
Both vanish. The cross term is bounded by their sum.
No source refit or incoming prior mismatch was omitted.

## 4. Complete physical currents

For immutable I, the actual physical jump changes beta but
not I or raw Y. The product rule therefore gives RPS17,
with the negative full physical beta-square and no hidden
derivative of the zero-ridge penalty (there is none).
The covariance of I with the bounded hidden-row L_Q beta
is at most C l. The feature part contributes C|b|^2.
Together with |b|<=C xi l, this gives RPS18.

The transport envelope is 2E[e V dot grad F].
Its conditional mean-gradient factor vanishes by the
normal equations E e=E e(beta-A)=0, so V may be centered.
Expanding grad F gives:
the main slope difference paired with grad u;
the grad b term paired with e(V-vbar)(beta-A);
and the b grad A term paired with e(V-vbar).
Uniform per-color first moments and bounded beta bound
the latter conditional moments by C(l+|b|).
The displayed slope and gradient bounds therefore give
|T_beta-T_nu|<=C xi r_nu/epsilon, without a second moment.

For sigma>1, the young-leg unbounded mean estimate spends
r+2 moments and gives the stated small raw current as well.
The stronger order premise is retained. All scale changes
would require their own observation derivative.

## 5. Surviving ordinary-parent current

Substituting R_beta=r_mu+(e_h-H) into its exact evolution
gives RPS21 with the correct signs. At fixed epsilon,
e_h and H tend to zero, while the recent currents vanish
under the declared sigma>1 conditions. The source converges
distributionally to T_mu. Along a moving epsilon schedule,
small amplitude of e_h-H does not justify discarding its
physical derivative or its endpoint terms.

The proved addition is a legal, coercive zero-ridge recent
risk and a complete vanishing relative source correction.
It supplies no sign or estimate for the ordinary-parent
transport and does not close the target.

# Independent audit of the noisy Shannon mass-padded current

Date: 2026-11-18 UTC. Auditor: /root/native_current.
Identifier: NSH31-A1, version 2.
Audited source: notes/root_noisy_shannon_mass_padded_current.md,
NSH31 version 2, exact Git blob
09a66294463a1802aef7e5267ec3742a895b5cf4.
The original audit is preserved in versions at Git blob
a224f2cad1ddb4b688fdc107541f41cd2da61bf5.
I checked the complete v1-to-v2 diff: it only states the entrance-mass
convention and the starting index n>=2 explicitly. No formula, source
allocation, or diagonal estimate changed, so the reconstruction below
applies unchanged to the bound version 2.

**Verdict: NO_GAP_FOUND in the complete conditional current reduction,
its finite-parameter estimates, or its stated diagonal.**
This does not prove NSH21 or the repository target. The integrated
native spatial covariance sign remains an independent obligation.

## 1. Frozen inputs and audit scope

I reconstructed the formulas from the original immutable-bit
populations, rather than assigning the native law to fictitious noisy
labels. I checked the exact source/receiver allocation against:

- EMB31 v1, fccaa59496b2f27bb6c799f25835a34772820041;
- FSO31 v3, 886f185b8dce8a461e410146edb7e2fae466f03c;
- NPS31 v2, 87b9882d9ab2856a3018073cb36517b88e208382;
- RSD31 v2, 7b16e55cb77dec90364c72eb79e4cc06d76b359c;
- RWT31 v3, 6e7ac0164355263ec1f7467ffa4e264466315ad6.

The actual common CPB row, its NFC fold/barrier, and its true receiving
values remain unchanged. This audit uses the inherited independent
checks of those foundational constructions; it reconstructs the new
Shannon algebra, the resulting current, its faces, and the parameter
dependence needed for the new diagonal.

## 2. First variations and the orientation of relative entropy

Let p=(1-u,u), z=delta+(1-2delta)u, and Psi(u)=H(z). The original
population first variations are

    beta_i=Psi+(i-u)Psi'
          =sum_j Q_delta(i,j)(-log p_delta,j).

Thus 0<=beta_i<=L=log(1/delta), and beta_i'=(i-u)Psi''. In
particular their Lipschitz constants are at most C/delta.

Direct expansion gives

    Psi(u')-Psi(u)+(u-u')Psi'(u')
        =KL(Ber(z(u)) || Ber(z(u'))).

This is the orientation used in NSH4. For frozen original sender
numerators N_i, write W=N_1-uN. Then

    sum_i N_i [beta_i(u')-beta_i(u)]
       =N d_delta(u,u')+W[Psi'(u')-Psi'(u)].

This proves the physical decomposition with its displayed signs.
Since W is even in the physical mark, pairing replaces the latter
first increment by one half the second increment, without
differentiating the sender row. FSO relative derivatives give the
full-mark bound C delta^(-2) min(1,|w|^2 r^(-2/sigma)).
The scalar Bregman bound is C delta^(-1)|u'-u|^2. Both small-mark
integrals and the large-mark integrals are finite at every fixed stage.

For the independent stable copy its coefficient is at most q_0/8,
while N>=q_0 P. Its entropy production is therefore at most D_q/8.
The added linear mass has zero frozen physical and copy current.

## 3. The logarithmic debit and exact positive remainder

The channel calculation is especially useful. Jensen within each row
of Q_delta gives

    sum_i p_i (delta beta_i)^2
       <=sum_j p_delta,j log^2(p_delta,j'/p_delta,j).

Every ratio lies between e^(-L) and e^L. Applying the elementary
scalar logarithm inequality and using sum_j p_delta,j'=1 yields

    sum_i p_i (delta beta_i)^2
       <=8e(1+L) KL(p_delta || p_delta').

No factor delta^(-1) enters this estimate.

Put b_i=A+beta_i, tau=1/2. The two arguments of the generalized
relative entropy debit are tau b_i and tau b_i+delta b_i.
For A>=4L both are at least A/4. Taylor's theorem for
a log(a/c)-a+c in the second slot, or its integral remainder,
therefore gives

    KL(tau b_i || tau b_i+delta b_i)
       <=2 (delta beta_i)^2/A.

The function is jointly convex in its two positive slots, so its
backprojection is bounded by the output integral with the same
original kernel. Using q_0 P_i<=N_i<=q_1 P_i gives exactly NSH12.
The choice A=128e(q_1/q_0)(1+L) pays at most D_q/8.

For each actual receiving ratio s=h'/h, the identity is

    tau B Phi(s)+(s-1)(B'-B)
      =-KL(tau B || tau B+B'-B)
        +tau B Phi(s [tau B+B'-B]/[tau B]).

The output Jensen remainder is the NPS likelihood relative entropy.
Equivalently the complete scalar-plus-output remainder is exactly
the integral in NSH14. All its slots are positive. The receiver s
is one physical value shared by all observations and horizons.
The horizon relative entropy is a decomposition of this retained
quantity and is not added a second time.

After the two one-eighth payments at least three quarters of the
original physical entropy production remain. Displaying only one
half in NSH15 is valid and leaves the stated further one quarter.
All native curvature source and half of the original convexity
source remain. Positive corner-source measures have the same
positive first variation and are retained with their actual source
chronology.

## 4. Literal receipts and the two faces

The functional has every original population derivative between A
and A+L. Its finite removal secant is consequently bounded by
(A+L) times the actual removed h mass. This applies to an atom,
a diffuse removal measure, and the fixed velocity stop, without
using a density for the removal time. The expanding-box receiver
is the inherited true h receiver; no artificial zero receiver is
inserted into the source computation.

The total positive h source is at most C theta. Since B_i<=A+L,
the upper source estimate in NSH16 follows. It is an upper bound
used in selecting parameters, not a second consumption of the
sources already retained in NSH15.

For the coarse face, H(z_delta(u))>=H(u)>=c u(1-u). A fixed tight
core supplies the inherited positive Brier gap. The first variation
bound prices the initial h deficiency by C(A+L)theta.

The symbol m_* in the coarse and fine offset must be read as the
actual unweighted entrance mass at the selected good base on the
fixed stopped experiment, as in RWT Section 1. If instead it denotes
the mass before the fixed stop or before that base, one adds the
already budgeted O((A+L)delta_M) face error. This is a convention,
not an additional unpaid term. A fixed tight core makes the coarse
gap independent of the subsequently larger velocity cutoff.

For the fine face,

    H(z_delta(u))<=H(u)+H(delta),
    integral P H(u)<=C sqrt(M integral P u(1-u)).

Both inequalities are valid for the original posterior. Substitution
of the full stable fine Brier estimate gives NSH18. The growing
offset A m_* appears on both faces and cancels in their comparison;
it is not erroneously declared small.

## 5. Raw decoder replacement and weak material tests

In the paired current the sole replacement is the scalar label in
the covariance. The original posterior and its first variations
remain unchanged. The RSD pointwise curvature payment and the
NSH7 kernel bound give

    |X_I-X_g|
      <=C_M delta^(-2)alpha/r
        +C_M delta^(-2)r^(-1) integral h A_W dmu.

Since the native source is at least a structural constant times
A(theta/alpha) integral h A_W, the latter term is absorbed with
factor C_M delta^(-2)alpha/(A theta r_f), exactly NSH19.
The alternative direct integrated bound follows from the original
native curvature budget. No physical mark is truncated.

The tests beta_i, or their padded versions, are admissible in RWT.
The identity

    sum_i p_i |beta_i'|
      =2u(1-u)(-Psi'')<=2

is correct because z(1-z)>= (1-2delta)^2 u(1-u).
The NSH proof does not require an unproved atomwise extension of
this identity: ordinary fixed C^1 bounds suffice.

## 6. Explicit dependence on growing test norms

It is useful to make one feature of the RWT v3 proof explicit.
Set

    B_b=1+max_i ||b_i||_infinity,
    D_b=max_i ||b_i'||_infinity.

Its right-hand side can be bounded by C(B_b+D_b) times

    C_(M,R)[alpha r_f^(-B_0)
              +sqrt(theta alpha r_f^(-B_0))]
       +theta+delta_M+R^(-sigma)+R^(-sigma/2)sqrt(theta),

plus the fixed-stage residual. Here C_(M,R) multiplies only terms
which tend to zero with alpha after M,R have been fixed. There is
no exponential dependence on the test norm in this proof.

To see this directly:

1. The source term e phi B h and the faces are linear in B_b.
2. The frozen kernel generator is linear in B_b, and costs
   C B_b integral e_*/r.
3. Moving the original posterior costs D_b times RWT14.
4. In the receiving cross, use the actual equality e'=e and
   d=e delta phi/(2B_b). Multiplying RWT16 back by 2B_b gives a
   source cost 4B_b Phi(s) and a square cost
   e^2(delta phi)^2/(4B_b). Since delta phi is bounded by
   C B_b min(1,|w|r^(-1/sigma)), the latter cost is also linear
   in B_b.
5. Source atoms and removal secants cost their actual mass times
   these same finite test bounds. They do not acquire a compact
   output inverse-density constant.

For the noisy Shannon tests, B_b=O(1+n) (also with the padding)
and D_b=O(e^n) when delta_n=e^(-n). Therefore theta_n=e^(-3n)
already gives

    (B_b+D_b)theta_n ->0,
    (B_b+D_b)sqrt(theta_n) ->0,
    (A_n+L_n)theta_n ->0.

In particular no replacement by e^(-n^2) is needed for validity;
that faster schedule would also be permissible.

Choose n>=2 to satisfy the stated delta<=1/4 convention. At each
n first select finite M_n to pay all actual removal terms, then
finite R_n above its source compact to pay the true output tails.
Finally choose alpha_n small enough for every remaining term.
The fixed inequality sigma K B_0<1 ensures positive alpha powers
in RWT; it also implies sigma K<1 for RSD. The requirement
theta_n log(1/alpha_n)>=n is compatible with these choices and
makes the fine entropy tend to zero. Taking the classical stage
first at each fixed parameter tuple is essential and is retained.

## 7. Remaining mathematical obligation

The audited reduction leaves the actual history lower bound NSH21.
Neither this audit nor the scalar likelihood inequality supplies the
sign of the integrated spatial coefficient covariance. The NGC
frozen-snapshot obstruction is compatible with every formula here.
A vanishing total h deficiency also does not authorize deletion of
h from an age-singular current.

The gain is a complete noisy Shannon alternative with only
logarithmic padding, all true receivers retained, and a valid
single diagonal. It is not a resolution of the original problem.


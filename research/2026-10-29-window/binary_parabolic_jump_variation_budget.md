# A terminal-layer absolute jump-variation budget for the original sharp martingale

Date: 2026-10-29. Author: /root/binary_current, with the endpoint maximal
bound and full parabolic weight suggested by /root.
Status: proved auxiliary estimate; independent audit requested.
The unrestricted coefficient-revelation and scalar-transfer obligations
in PJV6 remain unpaid. No actual law is changed.

Frozen dependencies:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
- OCM, ../2026-10-28-window/original_classical_row_budget_martingale_realization.md,
  068d2fd8522ac6671baa878b2fabea2983697aa6, especially OCM8--9.
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06.
- NBM, ../../near_binary_uniform_microscopic_copy_budget_20261027a.md,
  fb6d9edbeccc4dc30efbe578a274903e74ef5add.
- FCR, binary_flat_colour_action_reduction.md,
  3b373c391ae9df04b915687de6cb85dfba05c268.

## PJV1. Exact hypotheses and conclusion

Fix T>0, d, sigma in (0,2), and the original stable bounds. Let

    M_t=U_alpha(t,Z_t),       I in {0,1}, I in F_0,

be the ORIGINAL true square-integrable martingale from the sharp-family
realization. All its physical velocity jumps have compensator
k_t(w)|w|^(-d-sigma)dw dt, with k predictable, even, and in
[lambda,Lambda]. The multiplier may depend on the full retained past.
Write b=clip_[0,1] U_alpha. The inputs actually used are

    E|b(t,Z_t)-I|<=C alpha,                    t=0,T,
    E dist(M_t,[0,1])^2<=C alpha^2,            t=0,T,
    E[M]_T<=C alpha,
    |U_alpha(t,x,v+w)-U_alpha(t,x,v)|<=K |w|^alpha,     (PJV1.1)

where K is uniformly bounded, 0<alpha<=alpha_0<min(1,sigma), and the
last inequality holds at all phase points and times in the fixed strip.
These are exact MRP/OCM sharp-profile conclusions, not a uniform modulus
for their individual classical approximants. A possible continuous
martingale part of M is included in [M].

For tau>0 define the even parabolic response weight

    W_tau(w)=min(1, |w|^2 tau^(-2/sigma)).

Then, uniformly as alpha tends to zero,

    E int_0^T int W_(T-t)(w) |Delta_w U_alpha(t,Z_(t-))|
                                      k_t(w)nu(dw)dt
       <=C sqrt(alpha) log(e/alpha)^(3/2).             (PJV1.2)

The single terminal time has no effect on the dt integral. The bound
is for the original two-tag mixed law; neither tag is replaced by a
constant globally, and neither prior is made additive or frozen.

## PJV2. Rare terminal colour error gives an L1 maximal square-function gain

Put R_t=M_t-I. This is a true martingale because I is F_0 measurable.
The endpoint clipping and overshoot estimates imply

    E|R_T|<=C alpha,       E|R_T|^2<=C alpha,
    E|R_0|<=C alpha.

For the second inequality use |b-I|^2<=|b-I| and the squared overshoot.
Doob's weak-L1 and L2 inequalities give, for R^*=sup_(t<=T)|R_t|,

    P(R^*>u)<=min(1, C alpha/u, C alpha/u^2).

Integrate the first bound on (0,C alpha), the second up to a fixed
constant, and the third thereafter. Enlarging constants on a bounded
remaining alpha range proves

    E R^*<=C alpha log(e/alpha).                       (PJV2.1)

The endpoint BDG/Davis inequality at p=1, applied to M-M_0, therefore
gives

    E sqrt([M]_T)<=C alpha log(e/alpha).               (PJV2.2)

This estimate does use exact martingality. The weaker input
E[M]_T=O(alpha) alone would give only O(sqrt(alpha)).
All standard martingale inequalities apply to the full cadlag
martingale, including its continuous part and overshoot jumps.

## PJV3. A finite actual thinning pays absolute increments

Let a_t(w) in [0,1] be predictable, and suppose its total selected
intensity has the deterministic bound

    int_0^T int a_t(w)k_t(w)nu(dw)dt <= L.

Attach independent marker coins to actual jumps with acceptance a_t(w).
This only records jumps and never alters the phase law. Let N be the
selected count. Compensation and pathwise Cauchy--Schwarz give

    E int a_t(w)|Delta_w U_alpha| k_t(w)nu(dw)dt
        =E sum_selected |Delta M|
        <=E[sqrt(N) sqrt([M]_T)].                     (PJV3.1)

The exponential counting supermartingale implies

    E exp(theta N)<=exp[L(e^theta-1)],       theta>0.

In particular, for L>=1,

    E[N 1_(N>2L+2)]<=C(1+L) exp(-cL).                (PJV3.2)

For example the usual Chernoff tail follows directly from the displayed
mgf; summing its integer tails above 2L+2 gives PJV3.2. There is no
independence assumption between N and the martingale.

Split PJV3.1 according to N<=2L+2. The main part is paid by PJV2.2.
For the tail use Cauchy--Schwarz, PJV3.2, and E[M]_T<=C alpha. Thus

    E int a |Delta U_alpha| k nu dt
      <=C sqrt(1+L) alpha log(e/alpha)
        +C sqrt(alpha(1+L)) exp(-cL),        L>=1.    (PJV3.3)

The constant c can be decreased after taking the square root. An upper
bound L larger than the actual intensity is allowed. A fixed-p version
also follows from BDG and Holder: for 1<p<2 its right side can be
replaced by C_p(1+sqrt(L)) alpha^(1/p). PJV3.3 is the sharper bound
used below.

## PJV4. The whole parabolic weight is covered, including its terminal tail

The stable radial calculation gives

    int W_tau(w)nu(dw)=C_(d,sigma) tau^(-1).

Fix 0<h<T and use the thinning

    a_t(w)=1_(t<=T-h) W_(T-t)(w).

Its deterministic total intensity is at most

    L_h=C Lambda log(T/h).

Use PJV3.3 with an enlarged upper bound L>=max(1,L_h).

On the remaining terminal strip the sharp velocity modulus, rather
than a source estimate or an unretained Hessian, gives

    int W_tau(w)|Delta_w U_alpha| k_t(w)nu(dw)
      <=C K tau^(alpha/sigma-1)
         [1/(2+alpha-sigma)+1/(sigma-alpha)].          (PJV4.1)

To verify this, split the radial integral at tau^(1/sigma).
The constants are uniform for alpha<=alpha_0<sigma and fixed sigma<2.
In particular the contribution of 0<tau<h is at most

    C K h^(alpha/sigma)/alpha.                        (PJV4.2)

Choose

    h_alpha=T exp[-2 sigma log(e/alpha)/alpha].

Then L_h is O(log(e/alpha)/alpha), while
h_alpha^(alpha/sigma)/alpha is at most C_T alpha. The first term in
PJV3.3 is C sqrt(alpha) log(e/alpha)^(3/2), and its exponential tail
is smaller than C alpha for sufficiently small alpha. This proves
PJV1.2 with every physical mark and every time included.

## PJV5. Paid consequences and a priority correction

If F=Psi(U_alpha) with any fixed Lipschitz Psi, replace |Delta U_alpha|
by |Delta F| at the cost Lip(Psi). If ell_t(w) is any bounded predictable
even comparison row, evenness and lambda>0 imply

    E int_0^T |(1/2)int W_(T-t)(w)(ell_t-k_t)
                                      delta_w^2 U_alpha nu(dw)|dt
      <=C sqrt(alpha) log(e/alpha)^(3/2).              (PJV5.1)

The same bound holds with the absolute centered difference inside the
mark integral. Here both +/- receiving increments are controlled by
PJV1.2 and the original k_t is even. All these weighted operators are
absolutely well-defined by PJV4.1.

The count argument also pays UNWEIGHTED action on mark regions whose
total actual intensity is O(1/alpha), such as
|w|>=max(h,T-t)^(1/sigma) with h=T exp(-c/alpha). Its resulting bound
is O(sqrt(alpha)log(e/alpha)). A fixed cut |w|>=delta with
delta=alpha^q is paid whenever q<2/sigma (with the displayed logarithm).
Neither statement controls smaller unweighted marks.

By contrast, the FIXED critical radial weight

    omega_R(w)=min(1,(|w|/R)^sigma)

already has the simpler, stronger estimate

    E int omega_R |Delta U_alpha|k nu dt <=C_(T,R) sqrt(alpha),

by direct compensator Cauchy--Schwarz, since int omega_R^2 nu is finite.
Consequently the analogous all-colour action-weighted critical row cost
on |w|<=R is also already O(sqrt(alpha)). An earlier exploratory count
argument for this FIXED weight was weaker and is not a new result.
FCR4's O(alpha) estimate on flat states is stronger at its stated scope.

NBM already pays the microscopic auxiliary-copy current for the original
near-binary sharp family. PJV does not reclaim that result: its new
estimate concerns an ORIGINAL physical-time absolute jump variation
with a time-to-terminal parabolic weight. No assertion that this is the
unpaid mixed coefficient current is included.

## PJV6. The remaining coefficient-current interface

PJV controls terms that genuinely retain an ORIGINAL field increment
Delta U_alpha (or a fixed Lipschitz function of it), under the original
occupation and compensator. It does not control an arbitrary covariance

    Cov(I,k_t(w) | a noisy phase observation)

merely because its coefficient is multiplied by the same parabolic
response weight. Such a covariance can reveal the existing tag while
the actual field stays almost unchanged by jumps. Rewriting that term
as a paid field-increment response, with every other signed term and
source retained, is an additional mathematical obligation.

Similarly PJV5.1 is a weighted one-field action bound on the ORIGINAL
law. It is not a small difference of forward operators on all tests,
and it does not transfer the original clipping source to a new scalar
law. Those are the same precise scope restrictions as FCR and SCE.

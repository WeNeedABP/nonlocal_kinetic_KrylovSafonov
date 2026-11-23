# RDC36 — A large-cap endpoint ridge and an off-cone copy bound

21 November 2026 UTC. Author: `/root/contact_current`.
**Reference-observer theorem; independent audit requested.**

The causal hard-cap observer has a polynomial coarse face when its cap
is large. Its complete boundary-copy clock is nevertheless not bounded
by a cap-independent multiple of its own logarithmic information. The
failure occurs on the recent-jump endpoint ridge. A spatially dominated
off-cone region has a uniform relative bound instead. All dimensions
and all orders 0<sigma<2 are included below. These are statements about
the additive reference copy, not the rough original physical law.

## 1. Fixed amplitude, variable cap, and the actual boundary generator

Fix d>=1, 0<sigma<2, and a>0. At normalized age one, let p_C be the
CBF density with Levy measure

    M_C=int_0^1 (w ->((r-1)w,w))_#
          [a 1_(|w|<=C r^(1/sigma)) |w|^(-d-sigma)dw]dr,
    C>=1.                                            (R1)

Its complete boundary-copy generator is the VERTICAL generator

    B_C f(x,v)=a PV int_(|w|<=C)
                    [f(x,v+w)-f(x,v)]|w|^(-d-sigma)dw. (R2)

Define the positive absolute paired activity

    A_C(x,v)=(a/2)int_(|w|<=C)
       |p_C(x,v+w)+p_C(x,v-w)-2p_C(x,v)|
                                            |w|^(-d-sigma)dw. (R3)

Thus |B_C p_C|<=A_C. The age generator A_h of CBF is a different
phase-space generator and is not being substituted in R2.

Write beta=d+sigma, R_z=1+|x|+|v|, and

    delta_z=inf_(s in [0,1]) |x+s v|,
    N(z)=R_z^(-1-beta)(1+delta_z)^(1-beta).          (R4)

Replacing R_z by 1+|(x,v)| changes only structural constants.
The reflected constant-intensity stable-copy density p_infty satisfies
p_infty comparable to N, as do the upper bounds for each fixed-order
derivative. This is precisely the additive, mark-only setting of
Hou--Zhang Theorem 1.1, with the x reflection and fixed amplitude a.
No phase-dependent physical-kernel theorem is invoked.

## 2. A uniform upper profile for all caps

For every fixed derivative order j,

    |D^j p_C(z)|<=C_j N(z),       C>=1.             (R5)

Here D^j can be any fixed mixed phase derivative. We give the
domination argument, since a positive convolution alone would not
prove R5.

Split the copy into physical marks |w|<=1 and |w|>1. Denote the first
density by q_C and the second finite Levy measure by n_C. The small
copy includes the cap-one copy, and its remaining small-jump measure
has uniformly bounded moments of every order at least two. On the
fixed birth interval r in [1/2,3/4], a fixed small mark ball is present
for every C>=1. The affine Fourier directions eta+(r-1)xi therefore
give a uniform lower characteristic exponent

    Re Psi_small,C(xi,eta)>=c|(xi,eta)|^sigma-c'.    (R6)

All fixed derivatives of this exponent have uniform polynomial
bounds: the marks are bounded by one, and the compensated first
derivative is bounded using its sine factor. Fourier differentiation
and inversion consequently give UNIFORM Schwartz bounds

    |D^j q_C(z)|<=C_(j,N)(1+|z|)^(-N)              (R7)

for every fixed N. The full stable density has the global lower bound
p_infty(z)>=c(1+|z|)^(-2beta). Choosing N>2beta in R7 gives

    |D^j q_C(z)|<=C_j p_infty(z).                  (R8)

Let n_infty be the full stable large-mark phase measure, integrated
over all r in [0,1], and let ell=n_infty(R^(2d))<infinity. Then
0<=n_C<=n_infty and ell_C<=ell. The exact Poisson expansion implies

    |D^j p_C|
      <=e^(-ell_C) sum_(n>=0)|D^j q_C|*n_C^(*n)/n!
      <=C_j e^ell [p_infty*CP(n_infty)].             (R9)

CP(n_infty) denotes the normalized compound-Poisson probability.
The last convolution is exactly an additive kinetic stable-like copy
whose physical mark coefficient is

    a[1+1_(|w|>1)],

between a and 2a, with the same time-independent mark convention.
Hou--Zhang's UPPER estimate applies to it and gives R5. Thus the use of
that theorem remains within its stated mark-only hypotheses.

The same small-copy decomposition supplies a uniform compact lower
bound

    inf_(C>=1,z in K) q_C(z)>0                     (R10)

for every fixed compact K. Indeed q_C=q_1*nu_C, with nu_C a probability
having uniformly bounded second moment. A fixed ball has uniformly
positive nu_C mass, and q_1 is positive with a positive minimum on the
corresponding compact set. The positivity of this fixed bounded-jump
copy is also the elementary finite-jump-packet/core argument used for
the CBF/HHD observer. Consequently p_C has the same uniform compact
lower bound after retaining the zero-large-jump term, since ell_C<=ell.

## 3. The endpoint ridge is uniform up to half the cap

Fix L<infinity. There exist c_L,C_L,R_L>0 such that for every unit vector
theta, every |x|<=L, and

    R_L<=R<=C/2,

one has

    c_L R^(-beta-1)<=p_C(x,R theta)<=C_L R^(-beta-1),
    c_L R^(-beta)<=B_Cp_C(x,R theta)<=A_C(x,R theta)
                                              <=C_L R^(-beta). (R11)

The density upper follows from R5 because delta_z<=|x|<=L. For its
lower bound, retain exactly one big jump in the Poisson expansion,
with w in a fixed ball about R theta and r in an interval

    1-s_2/R <=r<=1-s_1/R,

where 0<s_1<s_2 are fixed. The remaining small-copy phase lies in a
fixed compact set. The cap condition holds uniformly for sufficiently
large R because |w|<=R+O(1)<=C r^(1/sigma). R10, the mark density
R^(-beta), and the birth interval of length comparable to R^(-1)
give the first lower bound in R11. This proof uses a true finite cap;
it is not an interchange of the limits R and C.

For the lower boundary current, split R2 into |w|<=1 and |w|>1.
Taylor pairing and R5 show that the first part is bounded below by
-C_L R^(-beta-1). The negative part from the -p_C term on |w|>1 has
the same bound. In the positive part retain w in a fixed ball about
-R theta. This ball lies within the cap for R<=C/2. Its receiving
phase (x,R theta+w) belongs to a fixed compact set, where p_C has a
uniform positive lower bound by R10. Its true mark density is
comparable to R^(-beta), giving

    B_Cp_C(x,R theta)>=c_L R^(-beta)-C_L R^(-beta-1).

Increase R_L to obtain the claimed positive lower bound.

For the absolute upper in R11, the small paired marks again cost at
most C_L R^(-beta-1). At fixed |x|<=L, R5 gives

    p_C(x,v')<=C_L(1+|v'|)^(-beta-1).

The convolution of this integrable velocity envelope with
(1+|w|)^(-beta) is bounded by C_L(1+|v|)^(-beta), since beta>d.
This elementary heavy-tail convolution follows by splitting whether
|w| or |v+w| is at least |v|/2. It bounds both large translations in
R3 and proves the last inequality in R11.

Since p_C=p_1*probability, C_*>=sup p_1 is a cap-independent upper
normalization. R11 gives

    log(C_*/p_C(x,R theta))=(beta+1)log R+O_L(1),
    (B_Cp_C/p_C)(x,R theta)>=c_L R.                 (R12)

It follows that any bound of the form

    B_Cp_C/p_C<=C_clock(C)[1+log(C_*/p_C)]

valid at every phase point must satisfy, along large caps,

    C_clock(C)>=c C/log C.                         (R13)

The lower obstruction already applies to the positive part of the copy
current. It is not cured by retaining its sign.

## 4. Off the recent-jump endpoint, the profile convolution is better

For each delta>0, on the region

    1+|x|>=delta R_z,

one has the uniform absolute estimate

    A_C(x,v)<=C_delta N(x,v),       C>=1.           (R14)

This alone is not a relative bound by p_C; a lower comparison is still
required wherever it is used. Here is the full convolution proof of
R14, including the large physical marks.

Put J(y)=(1+|y|)^(-beta). Hou--Zhang Lemma 2.7, or its direct line
integration proof, gives

    N(x,v) comparable to R_z^(-beta)
                                  int_0^1 J(x+s v)ds. (R15)

Also int N(x,v')dv'<=C J(x). This follows, for example, by integrating
the two-sided stable-copy estimate: the spatial marginal is the
ordinary d-dimensional stable density of a fixed scale.

We claim

    int J(w)N(x,v+w)dw<=C_delta N(x,v)              (R16)

in the displayed region. Split at |w|=c_delta R_z. Above that radius,
J(w)<=C_delta R_z^(-beta), and the preceding marginal bound gives
a contribution at most C_delta R_z^(-2beta). This is at most a
constant times N(x,v), whose defining delta_z is no larger than R_z.

Below that radius, 1+|x|+|v+w| remains comparable to R_z; the spatial
coordinate supplies the lower bound. By R15 this portion is bounded by

    C_delta R_z^(-beta) int_0^1
          int J(w)J(x+s v+s w)dw ds.

Uniformly for 0<=s<=1,

    int J(w)J(z+s w)dw<=C J(z).                    (R17)

For |z|>=1 split at |w|=|z|/(2s). On the first set the second factor
is at most C J(z); on the second set the first factor is at most
C s^beta J(z), and integrating the second factor costs s^(-d).
Since beta>d and s<=1, both bounds are uniform. For bounded z or
s=0 the estimate follows directly from integrability. This proves
R17 and then R16.

For |w|<=1, Taylor pairing, R5, and local comparability of N under
bounded vertical shifts give a contribution to A_C at most C N(x,v).
For |w|>1, R5 and R16 control both translated densities, while the
sending density has a finite tail rate. This proves R14.

## 5. A genuine uniform relative off-cone region

There are structural c_0>0 and C_0<infinity such that on

    |x|>=C_0,   |v|<=|x|/2,   |x|<=c_0 C,

one has

    p_C(x,v)>=c |x|^(-2beta),
    A_C(x,v)<=C p_C(x,v).                           (R18)

In this region delta_z is comparable to |x|, so N is comparable to
|x|^(-2beta). R14 gives the upper activity estimate in terms of that
profile. For completeness, the matching lower is the explicit
two-big-jump construction. Choose two disjoint birth intervals inside
[1/4,3/4] whose slope difference is bounded away from zero. For fixed
birth times, solve

    w_1+w_2=v,   (r_1-1)w_1+(r_2-1)w_2=x.

Under |v|<=|x|/2, both |w_i| are bounded above and below by fixed
multiples of |x|. The phase Jacobian is |r_1-r_2|^d, uniformly bounded
above and below. By taking c_0 small, both marks obey their true
birth-dependent cap bounds. The product mark density is at least
c|x|^(-2beta). Integrating the two birth intervals and a fixed compact
small-copy phase using R10, then retaining the two-jump Poisson term,
proves the lower in R18. The same argument is the normalized
spatially dominated coarse construction in LCD36.

Thus the recent-jump ridge R11 and the off-cone region R18 have
genuinely different complete copy clocks. A single cap-independent
entropy bound cannot represent both of them.

## 6. Kinetic scaling and actual-current scope

At physical age h,

    K_h^C(x,v)=h^(-d-2d/sigma)
                   p_C(x/h^(1+1/sigma),v/h^(1/sigma)).

The cap C is fixed during this age interval. Both B_h^C K_h^C/K_h^C
and the normalized absolute paired activity are h^(-1) times their
age-one counterparts. In particular R11's ridge costs R/h, while
R18 costs only C/h.

No derivative of a time-varying cap has been taken. If a later argument
chooses different cap parameters on different terminal strips, every
change of observer and its current face remains. Neither R14 nor R18
controls the normalized mass of the endpoint ridge on an actual
height-weighted posterior. The native common-receiver constraint and
the true physical receiving heights must still be used there; they
cannot be replaced by p_C's reference-law moments.

These results preserve LCD's polynomial coarse benefit. They show
exactly why that benefit does not, by itself, give a global inexpensive
copy clock. The next quantitative obligation is a same-carrier bound
for the ridge contribution or an exact positive original-current
payment on that region.

## Sources and provenance

* CBF32, `../../2026-11-19-morning-continuation/notes/root_nonstable_causal_birth_observer.md`,
  `5a96f340370216b76984fd1ae61193d06bb373ba`, read completely for the
  birth-dependent cap, scaling, and distinction between A_h and B_h.
* Hou and Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
  arXiv:2410.18614v2 (4 December 2024),
  <https://arxiv.org/html/2410.18614v2>, Theorem 1.1, Lemma 2.2,
  Lemma 2.7, and the exact mark-only assumption (1.4). The primary
  source was opened and these statements checked on 21 November 2026.
* TVA36, `current_scalar_copy_tail_vertical_activity.md`,
  `5c4dc1e16ef7637de015b1e1b27b95c7dd547bc1`, was re-read for the
  actual large-jump decomposition and derivative-boundary bookkeeping.
  Its scalar integrated tail gain is different from R5--R18, which
  hold in all dimensions and address a growing observer cap.
* LCD36, `particle_large_cap_coarse_density_and_uniform_lower_log_remainder.md`,
  `81eba9001a276f2fb7853b41dc5e3156b7d9c4e9`, supplies the adjacent
  coarse-face construction. `/root/height_particles` independently
  identified the scalar recent-jump ridge heuristic; the uniform
  finite-cap proof and off-cone activity comparison above were derived
  here. No broad archive-novelty claim is made.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.

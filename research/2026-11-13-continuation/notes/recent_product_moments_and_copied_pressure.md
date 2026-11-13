# Recent product sources retain velocity moments and pressure after a spatial copy

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **RMP**, version 1.
Status: auxiliary same-law moment comparison and copied-pressure estimate;
independent audit requested. The pure-recent source still retains its
unpaid 1/h term. No ordinary-parent pressure or communication estimate is
inferred.

BSC compares copied color masses. Here the copy is explicitly SPATIAL
ONLY, and the same short-age argument extends to the first two velocity
moments. It gives a small copied mean velocity and pressure close, in
weighted L1, to the fixed receiver covariance. The comparison uses the
actual full natural law and derivatives of the copy test, never phase
derivatives of the microscopic row.

## 1. Actual law and moment assumptions

Use NLA's full natural law Q=q_s g(v+w)/g(v), with the original first
product birth S and immutable bit I retained. The old source has actual
constant rate a and centered receiver eta proportional to
< v >^(-2(D+sigma)). Its covariance is a fixed positive matrix C_eta.
Assume D+2sigma>p for one fixed p>3. NML's exact fixed-dimensional lift
permits this for the original target; the native construction is then
run afresh in that fixed dimension. No dimension depends on alpha.

Let mu_c be the conservative ordinary tagged phase family at elapsed
age c, let m_c be its spatial marginal retaining S and I, and let

  B_c(ds,dx,dv,di)=m_c(ds,dx,di)eta(v)dv,
  mu_0=B_0.

The actual seeded recent family is

  nu_h(c)=e^(-c/h) mu_c
       +(1/h)int_0^c e^(-u/h) B_(c-u) Q_(c-u,c)du.  (RMP1)

All descendants use the same full physical continuation. This is BSC's
population, not a new reset law with rate 1/h. Equivalently it is the
old actual path weighted by its literal seeded source-count kernel.
The tag and original birth S remain observed; later reset times do not.

NML gives, uniformly over every product start with receiver eta and
arbitrary spatial/source measure of unit mass, the natural path moments
of all fixed orders below D+2sigma. Therefore RMP1 gives

  sup_(c,h) int |v|^p dnu_h(c)<=C_p,
  sup_c int |v|^p dmu_c<=C_p.                      (RMP2)

This bound is UNIFORM in h. It follows from the positive product-birth
mixture, whose weights sum to one, not from the crude L_h<=C(1+N)/h.

The full natural generator has the polynomial bounds

  |L_Q v|<=C(1+|v|),
  |L_Q(v tensor v)|<=C(1+|v|^2).                   (RMP3)

For the second formula retain the complete bracket:
L_Q(v tensor v)=v tensor a_Q+a_Q tensor v+M_2. The paired small-mark
odd part and full large-mark moment bounds give RMP3, as reconstructed
in NDP2--4 and NDP10. Only their upper bounds are used here. In
particular no inward-drift sign or pressure-production estimate is
needed for this note. Large marks are not removed.

## 2. Spatial copy and moment-valued comparison

Fix a positive smooth Student density k on R^D with
int|grad k|<infinity and |grad k|<=Ck. Put
k_rho(x)=rho^(-D)k(x/rho), 0<rho<=1. For each color i define

  N_(h,i)(s,y)=int k_rho(y-x)nu_(h,i)(c,ds,dx,dv),
  J_(h,i)(s,y)=int v k_rho(y-x)nu_(h,i)(c,ds,dx,dv),
  P_(h,i)(s,y)=int (v tensor v)k_rho(y-x)
                                      nu_(h,i)(c,ds,dx,dv),
  R_i(s,y)=int k_rho(y-x)m_(c,i)(ds,dx).

These formulas mean densities in y with respect to the finite birth
measure in s; no small birth fiber is normalized. Norms below integrate
s,y and sum colors and matrix components. The precise comparison is

  ||N_(h,i)-R_i||_1 + ||J_(h,i)||_1
        +||P_(h,i)-C_eta R_i||_1 <= C h/rho.       (RMP4)

It holds uniformly in c on the fixed common age strip and in the
classical index. A norm for the full vector/matrix can be substituted
at the price of a fixed dimensional constant.

### Proof for one actual source leg

Take psi(v)=1, a coordinate v_j, or v_jv_k. For an arbitrary bounded
Borel test H(s,y) with |H|<=1 define

  F(s,x,v)=psi(v) int H(s,y)k_rho(y-x)dy.

The old observed s is fixed during the leg. The exact full generator is

  (v.grad_x+L_Q)F
     =psi(v) v.grad_x(H*k_rho)(x)
                    +(L_Q psi)(v)(H*k_rho)(x).

There is no collision/space-copy cross term because the copy is spatial
only and physical jumps do not change x. Consequently its absolute
value is bounded by

  C rho^(-1)(1+|v|^3)                              (RMP5)

for every one of these psi. The birth receiver has a p>3 moment, and
NML controls that moment along the full descendant leg, uniformly in
its spatial start and in its source time. Polynomial localization in
Dynkin's formula and RMP2--3 therefore give a change of expectation at
most Cu/rho over an actual leg of length u. Taking the supremum over
bounded H yields the corresponding velocity-moment spatial-measure TV
estimate. No derivative of q_s, or of the physical flow, is taken.

At birth, the three moment measures are respectively m_(c-u), zero,
and C_eta m_(c-u). The conservative ordinary paths satisfy
X_c-X_(c-u)=int_(c-u)^c V_l dl. Thus the first-moment bound and the same
copy gradient give

  ||(m_(c-u)-m_c)*k_rho||_(colored TV)<=Cu/rho.     (RMP6)

This identity retains both color and original birth records. Combining
it with the one-leg estimate compares B_(c-u)Q_(c-u,c) with the current
product moments stated in RMP4, at cost Cu/rho.

For the seed, the identical argument with u=c compares mu_c=B_0Q_(0,c)
with B_c's copied moments, at cost Cc/rho. Insert these comparisons in
RMP1. The bound

  c e^(-c/h)+(1/h)int_0^c u e^(-u/h)du<=2h

proves RMP4. In particular the seed is included; there is no unsupported
pure-recent formula at c=0.

## 3. Copied conditional pressure and its explicit exceptional set

Sum colors and write N=N_h, J=J_h, P=P_h, R=R_0+R_1. Define the OWN
conditional moments of nu_h given (S,X+rho Z):

  b_h=J/N,
  Sigma_h=P/N-b_h tensor b_h.                     (RMP7)

They are not the conditional moments of the ordinary parent. Positivity
of k makes these definitions unambiguous on every nonzero birth fiber;
zero-mass fibers are irrelevant. The matrix Sigma_h is nonnegative.
Let epsilon=h/rho<=1 and theta=(p-2)/(p-1)>0. RMP4 gives
int N|b_h|<=C epsilon. Conditional Jensen and RMP2 give
int N|b_h|^p<=C_p. Interpolation then yields

  int N|b_h|^2<=C_p epsilon^theta.                 (RMP8)

Using P-C_eta N=(P-C_eta R)+C_eta(R-N) in RMP4, one obtains

  int N ||Sigma_h-C_eta||
      <=C_p[epsilon+epsilon^theta]
      <=C_p epsilon^theta.                       (RMP9)

Let c_eta be the smallest eigenvalue of C_eta. Outside a set E_(h,rho)
of N mass at most C_p epsilon^theta one has

  Sigma_h >= (c_eta/2)I,
  ||Sigma_h^(-1)|| <=2/c_eta.                     (RMP10)

Indeed take E where the operator-norm difference in RMP9 exceeds
c_eta/2 and use Markov's inequality. There is NO bound on the inverse
covariance inside E. In particular RMP9--10 do not establish uniform
integrability of Sigma_h^(-1), an uncopied rank trace, or ordinary-parent
pressure coercivity. The full p moment is still available for Holder
bounds of polynomial velocity observables restricted to this exceptional
set, with the corresponding explicit power of its mass.

For example at h=alpha^(1/2) and rho>=alpha^(1/8), its mass is at most
C alpha^(3theta/8). These constants use a fixed moment p and hence a
fixed lifted dimension. They are not uniform as p or D tends to infinity.

## 4. A paid transport term, and the source it does not remove

Keep the SPATIAL-ONLY observation just defined and its immutable-bit
posterior u=N_1/N. Its exact reverse-physical transport contribution is

  T_h=2 int (J_(h,1)-uJ_h).grad_y u.                (RMP11)

The relative spatial score of k_rho gives |grad_y u|<=C/rho (in fact
<=C u(1-u)/rho). RMP4 for both colors therefore proves

  |T_h|<=C h/rho^2.                               (RMP12)

Physical velocity jumps leave this spatial-only output unchanged, so
there is no omitted velocity-jump action in RMP11. A change in rho has
its OWN copy derivative and is not part of RMP12.

The forward source of nu_h is still (B_c-nu_h)/h. After this observation
it is (R_i-N_i)/h. At c=L-tau the exact reverse Brier source is

  S_h=[B(N)-B(R)-int R|u-v|^2]/h,
  v=R_1/R.                                       (RMP13)

Mass TV comparison gives only |S_h|<=C/rho. The factor 1/h cancels the
h in RMP4; it is not a small source term. This is the ordinary-parent
spatial flux which reappears in the short-age commutator, consistent
with HSF. Neither the small copied mean velocity in RMP8 nor its good-set
pressure in RMP10 permits erasing this term. Nor does either estimate
control the separate derivative of a shrinking spatial copy.

Thus the new quantitative input is a moment-valued true-source comparison
and a good-set pressure estimate on a completely specified recent
population. Any use in rank/entropy/current arguments must retain the
exceptional-set cost, the genuine 1/h source, the copy derivative, and
the distinction from the unchanged ordinary parent law.

## Exact sources and next obligation

- NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758,
  audit 860cc0e6c2ec920fe27f9508092543a28ddb3759.
- NDP v1 58b6c550cdbce48c05f300f89e9c978ccefb2af8:
  full natural first/second moment-generator upper bounds only.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
  BSC 88882729ae4723847f06e644d59d3a4c33dbae9e;
  HSF b8ba41dbaba041e45205784d955c6bd6b9aab4ea.
Current-window sources are under research/2026-11-13-continuation/.

The next concrete question is whether RMP9's explicit good-set pressure
can be used in a SAME-recent-population rank or entropy argument while
paying RMP13. No such implication, nor the original Holder target, is
proved here.

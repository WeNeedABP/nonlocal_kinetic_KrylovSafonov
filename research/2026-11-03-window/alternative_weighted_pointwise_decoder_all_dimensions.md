# A dynamic weighted posterior floor in every dimension

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete new auxiliary candidate; independent audit requested.

HBC's scalar algebra does not extend to vector velocity. This note
instead proves a DYNAMIC weighted barrier under the actual full row.
Far-jump gains in the terminal weight are paid by redistributing the
receiving integral. They are not bounded by an invalid absolute
relative-generator estimate. The result supplies a pointwise finite
weighted covariance floor in every dimension and the maximal
compensated-integrability exponent for the observed weighted density.

The FULL lower stable floor at all marks is used. A lower floor only
for small marks, sufficient for PSD/HBC, is not sufficient for the
far-receiving comparison proved here.

## WPD1. Exact law, fixed weight, and conclusions

Use PSD's actual kinetic law in dimension d>=1 and order 0<sigma<2:
X'=V, pure-jump velocity, no continuous velocity martingale, zero
symmetric-truncation drift, and the predictable even FULL row

 lambda |z|^(-d-sigma)<=K_s(z)<=Lambda |z|^(-d-sigma)
                                          for every z!=0. (WPD1)

The row may depend on the whole actual past. No initial phase or
velocity moment is assumed. Let the independent spatial observation
be Q=X_t+ell G, with PSD1's positive heavy kernel g and 0<beta<=sigma.
The exact isotropic stable spatial copy is included.

Fix the particular velocity weight

                    w(v)=(1+|v|^2)^(-1).            (WPD2)

Define the observed weighted density, mean, and covariance by

 rho_w(t,y)=E[w(V_t)g_ell(y-X_t)],
 pi_(w,y)(dv)=E[w(V_t)g_ell(y-X_t)1_(V_t in dv)]/rho_w(t,y),
 m_w(y)=int v pi_(w,y)(dv),
 Sigma_w(y)=int(v-m_w) tensor (v-m_w) pi_(w,y)(dv).

These are well defined, rho_w>0, and the moments are finite because
w, |v|w and |v|^2w are bounded. There are structural ell_0,c>0 such
that, when 0<ell<=ell_0 and t>=ell^(sigma/(1+sigma)),

              lambda_min Sigma_w(t,y)>=c Psi_sigma(ell)  (WPD3)

for almost every output y. In fact the stronger clipped-loss floor is

 inf_(|e|=1,b) int min(1,|e dot v-b|^2)pi_(w,y)(dv)
                                      >=c Psi_sigma(ell), (WPD4)

with Psi_sigma=ell for sigma<1, ell log(1/ell) at sigma=1, and
ell^(2/(1+sigma)) for sigma>1.

The same bounds hold after conditioning on a genuine incoming history,
with the stated future interval available. They concern this fixed
positive weight; no arbitrary terminal selection is admitted.

On a fixed positive-time buffer [t_*,T], the actual weighted observed
density consequently satisfies

 int_(t_*)^T int_(R^d) rho_w(t,y)^(1+1/d)dy dt
                                  <=C/Psi_sigma(ell). (WPD5)

Every divergence source and time face of the actual moment tensor is
retained below. This bound is scale dependent and does not imply
unobserved occupation absolute continuity or the target Holder result.

## WPD2. Local relative regularity of the weighted focal test

Fix terminal t and output y. Put u=t-s and

 F_s=F_s(X_s,V_s),
 F_s(x,v)=w(v)g_ell(y-x-u v).

Its free kinetic derivative is zero. The functions w and g obey

 |D_v w|/w+|D_v^2 w|/w<=C,
 |D g_ell|/g_ell<=C/ell,
 |D^2 g_ell|/g_ell<=C/ell^2.

Therefore, for all current x,v,

 |D_v log F_s|<=C(1+u/ell),
 |D_v^2 F_s|/F_s<=C(1+u/ell)^2.                     (WPD6)

Choose a fixed small r_*>0 and a small epsilon>0, both structural.
For 0<r<=r_* and ur/ell<=epsilon, values at velocity shifts |z|<=2r
are comparable by a fixed factor. In particular the local even
operator L_<=r, containing only marks |z|<=r, satisfies

 |L_<=r F_s|<=C(r+epsilon)^2 r^(-sigma)F_s.          (WPD7)

The proof is Taylor's formula, the relative local Hessian bound and
integral_(|z|<=r)|z|^2|z|^(-d-sigma)dz=C r^(2-sigma).

No global relative bound for L F_s is assumed. It can fail: a far
jump may simultaneously increase w and move the focal point into
the high-density part of g. The next argument keeps those positive
far arrivals explicitly.

## WPD3. The local forced excursion barrier

Take HBC's fixed smooth scalar phi: 0<=phi<=1, phi=0 on [-a,a],
phi=1 outside [-2a,2a], strictly positive off [-a,a], with a<1/16.
For a fixed direction e, center b and radius r let

                       A_r(v)=phi((e dot v-b)/r).

The SAME proof as HBC2 applies to the truncated operator L_<=r:

 L_<=r A_r>=c_0 r^(-sigma)-C_0 r^(-sigma)A_r.        (WPD8)

At the zero set the forcing uses only a fixed positive portion of
B_r. Nearby one compares the smooth test with a zero-set coordinate
while holding the arbitrary row fixed. The third-derivative estimate
is integrated only over B_r. Outside that neighborhood, A_r has a
positive minimum and the global truncated generator is bounded by
C r^(-sigma). No row derivative is used.

The exact local product identity and WPD6 give

 |int_(|z|<=r) Delta_zF_s Delta_zA_r K_s(dz)|
                  <=C(r+epsilon)r^(-sigma)F_s.       (WPD9)

Choose r_* and epsilon so that the right-hand coefficient is at most
c_0/4. Combining WPD7--9 yields fixed c_0',C_0'>0 with

 L_<=r(F_s A_r)>=c_0' r^(-sigma)F_s
                              -C_0' r^(-sigma)F_s A_r. (WPD10)

## WPD4. Far positive arrivals cannot concentrate in the narrow zero strip

At a fixed actual receiver x,v and row, write

 J_>r H(v)=int_(|z|>r)H(v+z)K_s(z)dz,
 q_>r=int_(|z|>r)K_s(z)dz<=C r^(-sigma).

Evenness gives L_>r H=J_>r H-q_>r H, with the gradient subtraction
canceling over every finite symmetric annulus.

Let delta=4ar. For every receiving velocity v', at least one of
A_r(v'+delta e), A_r(v'-delta e) equals one. Since F_s has bounded
logarithmic variation over these shifts,

 F_s(v')<=C[F_s(v'+delta e)A_r(v'+delta e)
                       +F_s(v'-delta e)A_r(v'-delta e)].

For |z|>2r, the shifted marks z+/-delta e have length greater than r
and are comparable in magnitude to z. Integrate the last inequality
against K_s(z), use its FULL upper bound, translate the mark, and
use its FULL lower bound at the same receiver. This proves

                   J_>r(F_s A_r)>=c_J J_>2r F_s.    (WPD11)

The row is never evaluated at the shifted receiver. Only its two
pointwise stable bounds in the mark variable are used. The translation
has unit Jacobian and at most two images; no differentiability of
K_s is needed.

The intervening annulus has the local bound

                   J_(r<|z|<=2r)F_s<=C_ann r^(-sigma)F_s.

Consequently, for EVERY 0<theta<=c_J,

 J_>r(F_s A_r)>=theta J_>rF_s
                                  -theta C_ann r^(-sigma)F_s. (WPD12)

To see the arbitrary small theta, first use the positivity of the
left side to retain theta/c_J of WPD11, then add back the annulus.
This is the key retained gain. Discarding all positive far arrivals
would not control the later terminal weighted mass.

## WPD5. Two generator inequalities and the exact ratio ODE

Combine WPD10 with the finite far loss and WPD12. Also

 L F_s=L_<=r F_s+J_>r F_s-q_>r F_s.

Using WPD7, choose one sufficiently small structural theta>0 so that

 L(F_s A_r)>=theta L F_s+c_1 r^(-sigma)F_s
                                     -C_1 r^(-sigma)F_s A_r. (WPD13)

For example the forcing lost in replacing J_>r F_s by L F_s is at
most theta times the fixed annular and local constants; choose it
below half the forcing in WPD10. Separately, dropping the positive
far arrivals gives the ONE-SIDED bound

                         L F_s>=-C_P r^(-sigma)F_s. (WPD14)

Shrink theta further so that theta(C_1+C_P)<=c_1/2. All inequalities
are uniform in output, incoming velocity, center, direction, and the
actual history. There is still no asserted upper relative bound for
L F_s.

Set

 P(s)=E F_s>0,
 D(s)=E[F_s A_r(V_s)],
 R(s)=D(s)/P(s),        0<=R<=1.

For a fixed y these expectations are absolutely continuous. The
original focal cancellation removes transport; the remaining bounded
smooth velocity tests have bounded absolute generators at each fixed
ell,r,u. Localization and then bounded convergence justify Dynkin
without an initial moment. Thus

 D'>=theta P'+c_1 r^(-sigma)P-C_1 r^(-sigma)D,
 P'>=-C_P r^(-sigma)P.                              (WPD15)

Where R<=theta, division by P gives

 R'>=(theta-R)P'/P+c_1 r^(-sigma)-C_1 r^(-sigma)R
                 >=[c_1-theta(C_P+C_1)]r^(-sigma)
                 >=(c_1/2)r^(-sigma).               (WPD16)

The sign of theta-R is essential: it is why the one-sided estimate
for P' suffices even if far jumps create a large positive increase
in the terminal weighted mass. A ratio already above theta cannot
cross below it, because the same inequality holds on the lower
sublevel. Absolute-continuous comparison therefore gives, on any
available window of length h,

              R(t)>=min(theta,(c_1/2)h r^(-sigma)). (WPD17)

No conditioning on an altered future or independence of a terminal
weight has entered this calculation.

## WPD6. Pointwise weighted tail and covariance in every dimension

Take

 ell^(1/(1+sigma))<=r<=r_*,
 h=epsilon ell/r.

The whole recent window satisfies ur/ell<=epsilon. Since
h r^(-sigma)<=epsilon, choose epsilon once smaller, if necessary,
so the linear branch of WPD17 applies. It follows that

 E[w(V_t)g_ell(y-X_t)
             1_(|e dot V_t-b|>a r)]
                   >=c ell r^(-1-sigma)rho_w(t,y).  (WPD18)

The required time is available under WPD1's stated positive-age
condition. The constants are independent of y,e,b. Conditional laws
and countable dense parameter sets give the corresponding posterior
statement, including Borel output-dependent directions and centers.

Layer cake from ell^(1/(1+sigma)) to the fixed r_* gives WPD4. For
sigma<1 the upper end contributes a fixed positive constant times
ell; at sigma=1 it gives the logarithm; for sigma>1 the lower end
gives ell^(2/(1+sigma)). The sufficiently small ell_0 can depend
on r_* and sigma.

Under the weighted posterior, choose a Borel minimum-eigenvector
of Sigma_w and center it at its weighted mean. Its actual squared
error dominates the clipped loss. Since the weighted second moment
is finite, WPD4 proves WPD3 in every dimension.

This is a genuinely dynamical result. It does not assert the false
algebraic implication that every vector probability with an ordinary
robust-dispersion lower bound has the same lower bound after radial
weighting. The full lower row in WPD11 supplies additional information
about the actual posterior law.

## WPD7. Full positive moment tensor and all-dimensional density bound

Let a(v)=(1,v) in R^(d+1), and on [t_*,T] form the actual observed
matrix

 M_ell(t,y)=E[w(V_t)a(V_t) tensor a(V_t)g_ell(y-X_t)].

It is positive symmetric and its trace is EXACTLY p_t(y), since
w(v)(1+|v|^2)=1. Extend it by zero in time outside the buffer. Its
whole-space trace mass is T-t_*.

In the interior, the rowwise divergence consists of

 E[(L_s phi_i)(V_s)g_ell(y-X_s)],
 phi_0=w,       phi_i=v_i w,  1<=i<=d.               (WPD19)

The flux of phi_i is the exact physical V_j phi_i, namely the
corresponding matrix entry. Every phi_i and its first two derivatives
are bounded. Hence the original even upper row gives a structural
absolute bound on L_s phi_i. All physical fluxes V_j phi_i are also
bounded. The interior divergence variation is at most C(T-t_*).
The two actual time faces are the first matrix columns at t_* and T;
their variations are bounded because w and v_iw are bounded.

Thus ||Div M_ell||_M<=C(1+T-t_*), uniformly in ell, with no initial
moment. Spatial cutoffs cost at most C/R times the integrable trace
mass. The full-plane cutoff passage therefore pays the normal-trace
hypotheses of Serre's compensated-integrability theorem in dimension
d+1, giving

          int (det M_ell)^(1/d)<=C ||Div M_ell||_M^(1+1/d). (WPD20)

The exact weighted disintegration identity is

       det M_ell=rho_w^(d+1)det Sigma_w.

By WPD3, (det Sigma_w)^(1/d)>=c Psi_sigma(ell). Inserting this in
WPD20 proves the claimed maximal-exponent estimate WPD5.

For a Borel spacetime set E on the buffer, positivity of the copy
kernel and Holder's inequality further give

 mu_w(E)<=C [ |E^(ell)| / Psi_sigma(ell)^d ]^(1/(d+1)), (WPD21)

where E^(ell) is its spatial ell-thickening (outer measure may be
used), and mu_w=dt E[w(V_t)delta_(X_t)]. The constant includes the
copy mass in B_1. Since w>0, a zero weighted occupation also means
zero original occupation. This is an explicit scale-dependent
thickening criterion, not a general absolute-continuity claim.

## WPD8. Dependencies and retained gates

The relative local derivative facts come from PSD1; no invalid global
relative generator of the PRODUCT w*g is imported. The local forced
barrier is HBC2 applied to marks <=r, with its row held fixed in the
near-zero comparison. WPD11--17 are the new far-arrival/ratio step.

Exact sources:

- PSD, `alternative_pointwise_source_decoder_and_relative_copy.md`,
  04fdc67572e5be662960468a7ecfe35b4db82a0d, independently audited in
  `pairing_audit_pointwise_source_decoder.md`,
  0d9586d2b5d9bfcfaef61e867dd9ceff20d60c24.
- HBC, `root_heavy_copy_barrier_and_scalar_covariance.md`,
  4f19565f5a4abd27e15548aa88d5fdd66694fb47; independent audit
  `alternative_audit_heavy_copy_barrier_covariance.md`,
  0713b57eec5f55b23e751801fbe33999cddff5f1.
- Serre, arXiv:1803.02641v3, Theorem 2.2, printed page 6,
  <https://arxiv.org/pdf/1803.02641>, independently opened and
  checked in the HBC audit. The finite-divergence and actual-boundary
  form, followed by the displayed cutoff, is the sole imported
  tensor theorem.

The full target's row hypotheses are sufficient for this auxiliary
posterior/density theorem, but its density bound diverges at small
observation. It gives no phase density, no zero-noise weighted
covariance floor, no common-clock communication, and no favorable
sign for the original copied-information current. The unrestricted
Holder target remains unresolved.

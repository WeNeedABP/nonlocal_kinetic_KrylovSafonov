# The projected first kinetic variation has spatial Sobolev gain

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PFG**, version 1.
Status: proved linear-response estimate; independent audit requested.
This is an actual finite-annulus first variation and a full-tail linear
operator estimate. It is NOT a nonlinear Krylov estimate for arbitrary
stable-comparable rows.

The calculation tests a spatial-forcing variant of the local Krylov
strategy. Averaging the physical observation time supplies a positive
spatial gain even though a single focal endpoint can be badly
concentrated. The proof keeps every physical mark in the linear kernel
and does not differentiate the perturbing coefficient.

## 1. A precise reference experiment and actual first variation

Work on R^d_x times R^d_v. Let nu(dw)=|w|^(-d-sigma)dw,
0<sigma<2, and let

    L_0 f(v)=(1/2)int delta_w^2 f(v)nu(dw),
    psi(eta)=int[1-cos(eta.w)]nu(dw)=c_(d,sigma)|eta|^sigma.

Fix kappa>0 and the constant reference kinetic generator

    A_0=v.grad_x+kappa L_0.

The initial nonnegative density f_0 has finite mass M_0 and obeys

    0<=f_0(x,v)<=B r(v),                               (PFG1)

where r is a positive probability density. Assume that every scalar
projection of r has a bounded density, uniformly over directions:

    sup_(|e|=1,u) int_(e.perp) r(u e+z)dz <=M_r<infinity. (PFG2)

A fixed smooth Student probability is an example. Neither compact
support in v nor a velocity moment is required. A bounded compactly
supported spatial density times r satisfies PFG1.

Let f_s^0 be the baseline forward density and r_s=P_s^(kappa L_0)r.
Positivity and the spatially uniform comparison solution give

    f_s^0(x,v)<=B r_s(v),       int f_s^0=M_0.           (PFG3)

Every projected marginal of r_s remains bounded by M_r, because it is
the convolution of the corresponding marginal of r with a probability.

Take a deterministic perturbation a(s,x,v,w), even in w, with
|a|<=M. First assume it is supported on one finite positive-radius
annulus in w and smooth in (s,x,v). For sufficiently small |epsilon|,

    q_epsilon=kappa+epsilon a

is an actual original-even stable-comparable row, with the full constant
stable kernel outside the annulus. Finite-rate perturbation of the
baseline constructs its actual law and gives the ordinary Duhamel
derivative at epsilon=0. If f_epsilon is the density, the signed first
variation f^1 satisfies

    partial_t f^1+v.grad_x f^1=kappa L_0 f^1+L_a^* f^0,
    f^1(0)=0.                                          (PFG4)

This statement can equivalently be obtained first for bounded tests from
the finite-interlacing path construction, then by the reference kernel.
No assertion of differentiability for an arbitrary infinite-rate
coefficient perturbation is needed below.

Define its spatial marginal rho^1(t,x)=int f^1(t,x,v)dv. The theorem is:
for every H<infinity and every

    0<=alpha<1/[2(1+sigma)],

one has

    ||rho^1||_(L^2(0,H;H_x^alpha))
       <=C_(d,sigma,kappa,H,alpha)
                  M [M_0+(B M_0 M_r H)^(1/2)].         (PFG5)

The constant is independent of the inner/outer annulus cutoffs and all
derivatives or moduli of a. The precise high-frequency statement is

    ||P_N rho^1||_(L^2((0,H) times R^d))
       <=C M (B M_0 M_r H)^(1/2)
                              N^(-1/[2(1+sigma)]),     (PFG6)

for dyadic N>=1, where P_N projects to N<=|xi|<2N. Smooth annular
Fourier projections satisfy the same bound.

## 2. The exact projected Fourier formula

Use the Fourier convention exp[-i(xi.x+eta.v)]. Solving the constant
kinetic Fourier characteristics in PFG4 and setting eta=0 at the
terminal time gives

    rhohat^1(t,xi)
      =int_0^t exp[-kappa h^(sigma+1)psi(xi)/(sigma+1)]
         int nu(dw) [cos(h xi.w)-1]
         int exp[-i h xi.v] ahat_f(s,xi,v,w)dv ds,
    h=t-s,                                             (PFG7)

where ahat_f is the x-Fourier transform of a(s,x,v,w)f_s^0(x,v).
The cosine is exact: increment evenness removes the imaginary and
compensation terms before integration. The baseline large marks and
small stable part have not been truncated; only the perturbation was
temporarily annular for its actual derivative interpretation.

Write

    b(s,x,v,w)=a(s,x,v,w)f_s^0(x,v)/r_s(v).

This is well defined since r_s>0. Although b need not be uniformly
integrable in w without a mark weight, for EVERY w,

    int dx dv r_s(v)|b(s,x,v,w)|^2
       =int |a|^2(f_s^0)^2/r_s <=M^2 B M_0.             (PFG8)

PFG7's inner velocity integral is the directional Fourier transform of
r_s(v) bhat(s,xi,v,w). The distinction between b and a is essential:
PFG8 uses the actual baseline density rather than assuming it is a
product at positive time.

## 3. Velocity Plancherel along the observation-age ray

Fix s,xi,w, put e=xi/|xi|, and disintegrate v=u e+z with z perpendicular
to e. For any square-integrable test c(v), Cauchy--Schwarz on the
transverse fiber and PFG2--3 give

    int du |int_(e.perp) r_s(u e+z)c(u e+z)dz|^2
                                      <=M_r int r_s(v)|c(v)|^2dv.

One-dimensional Plancherel therefore implies

    int_R |int r_s(v)c(v)exp[-i eta e.v]dv|^2deta
                                 <=C M_r int r_s(v)|c(v)|^2dv. (PFG9)

Apply this with c=bhat(s,xi,.,w), change eta=|xi|h, and integrate xi
over N<=|xi|<2N. Plancherel in x and PFG8 then yield, for every age
interval I and every fixed w,

    int_0^H ds int_I dh int_(N<=|xi|<2N)
       |int r_s(v)bhat(s,xi,v,w)exp[-i h xi.v]dv|^2dxi
                         <=C M_r M^2 B M_0 H/N.         (PFG10)

Extending the h integral to the whole real line is only an upper
bound for this nonnegative square. No extension or change of the
physical process is made. The direction e may vary with xi because
the projected density bound in PFG2 is uniform over e.

## 4. Full marks and dyadic kinetic ages

Restrict PFG7 to h in [b,2b], b>0. On |xi| in [N,2N],

    |cos(h xi.w)-1|<=C min((N b |w|)^2,1),
    exp[-kappa h^(sigma+1)psi(xi)/(sigma+1)]
                              <=exp[-c N^sigma b^(sigma+1)].

The exact full stable mark integral is

    int min((N b |w|)^2,1)nu(dw)=C_(d,sigma)(N b)^sigma. (PFG11)

Minkowski's inequality in the joint L2(s,h,xi) space, PFG10, and
PFG11 bound the integrand after its w integration. Cauchy--Schwarz
in the remaining age interval, of length b, then gives

    ||P_N rho^1_[b,2b]||_L2(t,x)
       <=C M (B M_0 M_r H)^(1/2)
          N^(sigma-1/2)b^(sigma+1/2)
                       exp[-c N^sigma b^(sigma+1)].     (PFG12)

The change (t,h) to (s=t-h,h) has Jacobian one, and its physical
domain is simply enlarged to 0<=s<=H in applying PFG10. This keeps
the actual time/age chronology.

Let b_N=N^(-sigma/(sigma+1)), and decompose positive ages into
[2^k b_N,2^(k+1)b_N], k in Z. PFG12 becomes the PFG6 right side times

    2^(k(sigma+1/2))exp[-c 2^(k(sigma+1))].

This is summable over all k: geometric decay at k->-infinity and
exponential decay at k->infinity. Summing the age blocks proves PFG6.
Finally sum the squared spatial blocks with weight N^(2alpha);
the strict range in PFG5 makes that series converge.

At |xi|<=1, the total mass bound and PFG7 give

    |rhohat^1(t,xi)|<=C_H M M_0 |xi|^sigma,

so the bounded low-frequency region has a finite L2 contribution.
This proves PFG5. It also records the correct zero spatial frequency:
the first variation preserves total mass, so rhohat^1(t,0)=0.

## 5. Full-row linear operator and exact nonlinear limitation

All estimates retain the full integral PFG11. For an arbitrary bounded
even a without annular support, truncate only a to expanding finite
annuli in PFG7. For every fixed nonzero xi and positive age, the cosine
and sigma in (0,2) give absolute mark domination. Dominated convergence
defines a unique full-row distributional linear-response operator.
The uniform PFG5 bound, weak compactness, and identification by PFG7
give the same spatial Sobolev estimate for that operator. This last
statement is an analytic linear map, not an unproved differentiability
assertion for a full infinite-activity path law.

PFG shows why RLO/STO's outgoing/focal concentration does not immediately
settle time-integrated spatial forcing. At one focal time the source's
velocity oscillation can align with h xi. Across physical observation
times that alignment is measured by the directional Plancherel integral,
and the kinetic age balance gives a strictly positive gain.

The nonlinear gap is also exact. Replacing f_s^0 by an arbitrary actual
occupation does NOT supply PFG8--10. An actual velocity marginal may be
singular, and a smooth spatial marginal alone does not provide the
needed conditional velocity-density or mixed-norm bound. Uniform scalar
velocity concentration, such as PTC, is weaker than this bound. A
fractional velocity energy substitution would still have to control its
spatial-frequency sum under the same actual law.

No uniform bound on the nonlinear remainder in epsilon, no summability
of a full perturbation series, and no projected Krylov theorem for the
native rows has been proved here. The next concrete question is whether
the actual SAME-field source/curvature budgets supply a mixed spatial
and velocity-energy norm that can replace PFG8--10, or whether a dual
argument avoids that norm.

Source context (not an imported nonlocal theorem): Hao--Zhang,
arXiv:2609.15534v1, Section 2.1, was read directly in this run. Its local
coefficient-potential rectangle motivated keeping the physical time,
age, and fine projection distinct. The proof above is a direct stable
Fourier calculation. SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`,
fixes the exact stable normalization. The relevant saved counterexample
scopes are RLO `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7` and STO
`6477dda19c893a9588353ae1c56801d02188d3b2`.

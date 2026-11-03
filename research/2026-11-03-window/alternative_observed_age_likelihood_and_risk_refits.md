# Observed source ages: relative colored densities and risk-weighted refits

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidates; independent audit requested.

Two observation classes admit a multiplicative improvement of CST's
joint-L1 comparison. The first is a compact periodic spatial observation
in every dimension and at every physical order. The second is a
one-dimensional heavy-tailed spatial observation when sigma>1. These
are statements about observations of the SAME original law and true
source futures. No absolute favorable current sign is obtained.

## OAL1. Original law, genuine source, and observed colors

Use a conservative actual kinetic law X'=V with a pure-jump velocity,
zero symmetric-truncation drift, no continuous velocity martingale,
and predictable increment-even stable upper bound of order
0<sigma<2. Its row may depend measurably on its whole past. Retain an
immutable initial binary label I and a genuine fixed finite source
lambda0 dt Gamma(dw), with Gamma centered, supported in |w|<=B, and
b2=int |w|^2 Gamma(dw). An even bounded channel is a special case.

Keep the equilibrium-seeded linear source age

    T_eta(t)=lambda0 exp(-t/eta)
       +eta^(-1)sum_(source s<=t)exp(-(t-s)/eta).

Every source jump is a jump of the unchanged physical row. Its actual
POSTvelocity and future are retained. The source has a fixed constant
rate, so disintegration of its PREhistory at deterministic s is the
ordinary PREhistory law, with the original label included.

For an independent translated spatial observation kernel q_ell let

    p_i(t,y)=E[1_(I=i) q_ell(y-X_t)],
    n_i(t,y)=E[T_eta(t)1_(I=i)q_ell(y-X_t)].          (OAL1)

On a torus the argument is taken modulo its unit lattice; this changes
only the observation and imposes no periodicity on the physical law.
Write pi_i=P(I=i). Conservativity and constant source intensity imply
int p_i=pi_i and int n_i=lambda0 pi_i at every time. A zero-mass color
can be omitted.

## OAL2. All dimensions/orders with a compact spatial observation

Fix an observation order 0<beta<2. Let g_ell be the isotropic beta-stable
density on R^d with Fourier transform exp(-ell^beta |xi|^beta), and
let q_ell be its periodization to R^d/Z^d, for 0<ell<=1. Then

    min q_ell>=c ell^beta,
    ||q_ell||_infinity<=C ell^(-d),
    ||D^2 q_ell||_infinity<=C ell^(-d-2).            (OAL2)

The standard whole-space two-sided stable density estimate proves the
first bound by retaining one lattice point a bounded distance from y.
Scaling, the stable Hessian bound, and summation of the tails prove the
other two. The source input and derivative reconstruction are the
same as DNT2, now with beta in place of sigma; no physical beta-order
assumption is made.

Uniformly for 0<=t<=T and every y, i,

    |n_i/(lambda0 p_i)-1|<=epsilon_C,

    epsilon_C=C[b2 eta^2 ell^(-d-beta-2)
                  +eta^(1+sigma)ell^(-d-beta-sigma)]. (OAL3)

This bound is useful when its right side is small. It has no initial
phase moment or initial density premise.

### Proof with the actual PREhistory and POSTfuture

Fix s=t-u and its actual PREhistory. For the ordinary future use the
focal test

    phi_r(x,v)=q_ell(y-x-(t-r)v),       s<=r<=t.

Its free kinetic derivative is zero. The even upper-row bound and
the symmetric second difference give

    ||L_v phi_r||_infinity
          <=C (t-r)^sigma ell^(-d-sigma).           (OAL4)

Indeed split marks at ell/(t-r), use the Hessian inside and twice
the supremum outside. Periodicity causes no difficulty for this
absolute estimate. Focal Dynkin and integration in r compare the
ordinary conditional observed density to
q_ell(y-X_s-uV_s) with error
C u^(1+sigma)ell^(-d-sigma).

For the true source future the same argument starts from V_s+W and
uses the same bound, uniformly in that actual POSTvelocity. Averaging
the centered source mark cancels the first Taylor term, leaving at
most C b2 u^2 ell^(-d-2). Thus the difference of source and ordinary
conditional observed densities is at most

    C[b2 u^2 ell^(-d-2)+u^(1+sigma)ell^(-d-sigma)].

This uses neither a changed-history comparison of rows nor a fake
free future. The two actual future laws are compared separately to
the same focal test. Both have the same uniform generator estimate.

Multiply by the PREhistory color indicator and integrate. The
ordinary conditional future integrates back to p_i(t,y), by the
tower property. Exponential age averaging, including its exact seed,
therefore gives

 |n_i-lambda0 p_i|
   <=C lambda0 pi_i[b2 eta^2 ell^(-d-2)
                      +eta^(1+sigma)ell^(-d-sigma)].

Finally p_i>=c ell^beta pi_i by OAL2. This proves OAL3 component by
component, with all constants independent of the color masses.

## OAL3. A noncompact one-dimensional alternative when sigma>1

Observe one scalar projection e.X, |e|=1, using the real-line
beta-stable density g_ell, where

    0<beta<sigma-1,       p=1+beta<q<sigma.

The physical dimension may be arbitrary, but only this ONE projection
is observed. With source marks projected by e, the definitions OAL1
are unchanged. For eta,ell<=1 and 0<=t<=T,

    |n_i/(lambda0 p_i)-1|<=epsilon_H,

 epsilon_H=C_T[b2 eta^2/ell^2
             +eta^(q+q/sigma)/ell^q
             +ell^(-2p)exp(-c ell/((1+B)eta))].     (OAL5)

No lower bound on the unobserved spatial density is required, and no
periodization or initial velocity moment is used. The heavier-than-
physical observation tail is essential for this proof: p<sigma.

### Conditional centered displacement estimate

Because sigma>1, the original velocity increments are integrable
martingale increments after every genuine stop. For a future lag u,
write its scalar position as the free forecast plus Z. The usual
conditional stable maximal split gives, for q<sigma,

    E[Z|incoming history]=0,
    E[|Z|^q|incoming history]<=C u^(q+q/sigma).     (OAL6)

These are also true from the actual source POSThistory. Incoming
velocity cancels from Z; no moment of that incoming velocity occurs.
The finite-first-moment assertion here is why sigma>1 is explicit.

The beta-stable kernel has

    g_ell(a-z)/g_ell(a)<=C(1+|z|/ell)^p,

and its centered Taylor remainder satisfies, uniformly in a,z,

 |g_ell(a-z)-g_ell(a)+z g_ell'(a)|
       <=C g_ell(a) min((|z|/ell)^2,(|z|/ell)^p)
       <=C g_ell(a)(|z|/ell)^q.                    (OAL7)

For |z|<=ell use the relative Hessian and bounded-shift comparability.
For |z|>=ell use the polynomial ratio bound and the relative score;
p>1 pays the compensating linear term. The final inequality uses
p<q<2. Combining OAL6--7 gives relative conditional error
C(u^(1+1/sigma)/ell)^q about the common free forecast kernel.

For the source, average over its centered bounded mark first. If
uB<=c ell, its free-source comparison costs C b2 u^2/ell^2. The
postsource conditional remainder has the same OAL6 bound and its
kernel center is shifted by at most c ell. Consequently for

    0<=u<=u_*=c ell/(1+B),

with c small enough, the ordinary forecast comparison is bounded
below by half the free forecast kernel, and the source/ordinary
conditional ratio differs from one by at most

    C[b2 u^2/ell^2+(u^(1+1/sigma)/ell)^q].          (OAL8)

### Long source ages are bounded before being discarded

To control u>u_* pointwise, not just in total mass, use the same
conditional moment estimate to retain probability at least one half
of |Z|<=C u^(1+1/sigma). The kernel ratio bound gives the ordinary
conditional lower bound

    c g_ell(a)(1+u^(1+1/sigma)/ell)^(-p).

For the source the upper bound is

    C g_ell(a)[1+(uB/ell)^p
                         +(u^(1+1/sigma)/ell)^p].

Thus on 0<=u<=T the ratio of true source to ordinary conditional
observations is at most C_T ell^(-2p). This is valid at every
PREhistory. Integrating those conditional ratios preserves the
comparison to p_i(t,y). Averaging OAL8 over the short exponential
ages gives the first two terms of OAL5. The remaining age mass is
at most exp(-u_*/eta), and the just-proved ratio bound pays it
pointwise. The equilibrium seed is exact. This completes OAL5.

## OAL4. Relative colors turn both refits into ordinary-risk errors

The following elementary consequence applies to either OAL3 or OAL5,
or to ANY other valid componentwise relative comparison. Suppose
0<=epsilon<=1/2 and write

    bar n_i=n_i/lambda0=p_i(1+e_i),  |e_i|<=epsilon,
    p=p_0+p_1,          b=p_1/p,
    bar n=bar n_0+bar n_1,  B=bar n_1/bar n.

Let R=int p b(1-b) be the ordinary observed binary quadratic risk.
Then

    |B-b|<=4 epsilon b(1-b),
    int (p+bar n)(B-b)^2<=C epsilon^2 R.           (OAL9)

Indeed the exact numerator is b(1-b)(e_1-e_0), divided by
1+b e_1+(1-b)e_0. Both denominators used in the two refits are
therefore retained; neither is replaced by an unrelated population.

The function (a_0,a_1)->a_0 a_1/(a_0+a_1) is increasing in each
argument and homogeneous of degree one. Hence, pointwise and after
integration,

    (1-epsilon)R<=R_age<= (1+epsilon)R.             (OAL10)

The color masses agree exactly. If E=int p b^2 and
E_age=int bar n B^2, then E=pi_1-R and E_age=pi_1-R_age. Thus the
actual entropy discrepancy obeys the sharper estimate

    |lambda0 E_age-lambda0 E|<=lambda0 epsilon R. (OAL11)

The error is proportional to the ORIGINAL observed risk, not just
to total mass. This is useful only in addition to, not in place of,
a genuine risk bound and an exact source/current identity.

## OAL5. Scope and remaining use

For the compact observation, eta=ell^M makes epsilon_C tend to zero
when M>max((d+beta+2)/2,(d+beta+sigma)/(1+sigma)). For the scalar
heavy observation, any sufficiently large fixed M works in OAL5.
These are genuine source-age/copy diagonals with explicit powers.

The result does not compare unobserved age populations by likelihood.
It does not justify conditioning physical dynamics on the observation,
nor assert an original stable row under such conditioning. It also
does not establish a favorable sign of either the entropy discrepancy
or the physical information current. Compact periodization or a new
observation order changes the copy family; an existing reflected-
kinetic-copy current identity cannot be imported unchanged without
checking that family's actual derivative terms.

OAL9--11 are algebraic and may be inserted into any correctly matched
old/new population ledger. They sharpen its error terms but leave
its four faces, true source reaction, and any copy derivative debt
in place. In particular no unrestricted Holder conclusion follows
from relative observation likelihood alone.

Exact supporting files:

- CST, `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`: true focal comparison,
  source PREhistory, immutable label, and equilibrium seed.
- DNT, `root_all_dimensional_source_tail_necessity.md`,
  `b03474f06ad209e237b2ab54cdbfab64bd58df4a`: whole-space stable
  density normalization, primary bound, and derivative reconstruction.
- Independent DNT receipt,
  `alternative_audit_all_dimensional_source_tail_necessity.md`,
  `7d1085860b95ff6316ad27584d09d6550811680f`.

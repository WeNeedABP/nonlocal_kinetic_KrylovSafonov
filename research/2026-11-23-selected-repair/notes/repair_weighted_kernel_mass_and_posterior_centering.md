# Exact mass centering leaves the source-dependent posterior covariance

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **MPC37**.
Status: **exact auxiliary centering identities; no residual payment claimed**.

Use QRC37 at frozen blob `6087ed009d4a9b09f7e37628c709143ababd3f6b`,
USP37 `066544f4eded3babe505acc900ebde741d4d5edb` and PMI37
`68cb258ad218967e85a6f72472db5ad08a960540`. Their full formulas were
read and reconstructed in this window. The following preserves a useful
but limited centering calculation requested by the root.

## 1. The mass of the complete kernel current

At a fixed source and actual even row q(z,w), let

    k=K w, m_N=int k(e)de,
    G_(q,N)=K partial_t w+L_q(Kw)-w C_tK.

The literal copy acts on the Gaussian factor and keeps the current
relative potential weight fixed. Since q is frozen at its source and
each translated kernel has mass m_N,

    int G_(q,N)(t,z,y)dy
          =partial_t m_N-C_t m_N=:rho_N(t).              (MPC1)

The expression does not depend on q or z. The symbol C_t m_N is the
ACTUAL boundary addition of the Gaussian with w fixed; it is not the
mass of a convolution of k. Every physical stable mark has zero mass
separately, so no receiver symmetry or moment of mu is used.

Consequently the loss-weighted term in QRC expands EXACTLY as

    int mu(dz)int G_(q,N)(xi-r_N)^2dy
       =rho_N int xi^2 dmu
           -2 int mu(dz)xi(z)int G_(q,N)r_N dy
           +int mu(dz)int G_(q,N)r_N^2dy.                (MPC2)

A zero or known averaged mass current controls the first term only.
The posterior decision r_N depends on N, so it cannot be extracted
from the covariance average in the other two terms.

## 2. Averaged mass scaling and its finite-cutoff sign

The potential agent observed the following exact RTO scaling, which
can be checked directly in USP's formula. Write h=T-t and
delta=epsilon/h. Change from the free chart to the current physical
chart, then rescale phase by diag(h^(1+1/sigma),h^(1/sigma)). The same
stable Poisson scaling used in CFC turns the entire remaining future
field into one normalized field on (0,1). Both k's Gaussian covariance
and the Student future potential then depend on t,T,epsilon only through
that normalized field and delta. The spatial Jacobian cancels from m.

Thus, under a common normalized realization,

    E_N m_N^epsilon(t)=f(delta),
    f(delta)=E int K_Sigma(e)exp(-gamma P_N^delta(e))de.   (MPC3)

For increasing delta the future integral defining P_N^delta decreases
pointwise, so f is nondecreasing. Since delta increases with calendar t,

    d/dt E m_N^epsilon(t)>=0                             (MPC4)

in the distributional sense and at every justified ordinary derivative.
The finite-cutoff complete mass current in MPC1 has this averaged sign.
At delta=0 the normalized formula is age independent and its averaged
mass derivative is zero. This last assertion is a statement about the
complete averaged mass, not permission to differentiate two separately
divergent age-zero expressions.

The late-time majorant in USP also gives, for epsilon<=h/2,

    0<=E[m_N^epsilon(t)-m_N^0(t)]
                          <=C_gamma (epsilon/h)^(b_0/sigma). (MPC5)

Indeed exp(-gamma x) is gamma-Lipschitz on x>=0; the omitted normalized
tail of the potential is bounded in expectation by the integral of
C h_u^(-1+b_0/sigma)h^(-b_0/sigma) over 0<h_u<epsilon.

If a source-only multiplier a(t,z) is independent of realized N, then
the first term in MPC2 with xi^2 replaced by a factors after averaging.
For nonnegative a it is favorable by MPC4. Nothing in MPC3--MPC5
centers an N-dependent old decision or its square.

## 3. The actual physical posterior covariance after Euler centering

There is a second exact way to see the residual. Fix one current
positive convolution kernel k, and let

    p=k*mu, pi_y(dz)=k(y-z)mu(dz)/p(y), r(y)=E_(pi_y)xi,
    Delta_w r(y)=r(y+L_t w)-r(y).

Change output variables in the physical receiving term and subtract
its field-linear source contribution. QRC's complete quadratic identity
gives

    completed physical current
      =int mu(dz)int k(y-z)dy int q(z,w)nu(dw)
                              [Delta_w xi-Delta_w r(y)]^2
        -2 int dy p(y)int nu(dw)Delta_w r(y)
                                      Cov_(pi_y)(q_w,xi). (MPC6)

The identity uses the same actual q, old decision, prior and kernel.
No source field has been declared passive. The covariance is

    Cov_(pi_y)(q_w,xi)=E_(pi_y)[q_w(xi-r(y))].            (MPC7)

For a constant floor a0 the covariance vanishes exactly by the Euler
identity; this is QRC's positive constant-floor decision square. For
a source-dependent excess it need not vanish. Evenness in w allows
the last term to be written equivalently as

    -int dy p(y)int nu(dw)delta_w^2 r(y)
                                      Cov_(pi_y)(q_w,xi). (MPC8)

This is the quadratic-risk version of PGR's hard posterior determinant.
The linear-in-Delta r display MPC6 is first read on symmetric finite
annuli. MPC8 is its paired full-mark form; no uncompensated first moment
of the stable kernel is assumed when sigma>=1. The joint square and
the paired small core have their usual quadratic cancellation.
The posterior covariance has not become an actual physical first
increment Delta xi. In particular a bounded or zero total mass of the
kernel current cannot by itself pay MPC8 by ACP's small phase energy.

MPC6 can be combined with a declared portion of the positive gray
energy to retain a near-full decision square as in QRC. That retains
MPC8 and every actual weighted-copy term. Any further cancellation
must use a new estimate, raw optimizer information, or native geometry;
it does not follow from either centering identity alone.

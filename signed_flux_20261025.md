# Signed-flux probes in the 2026-10-25 window

Status: auxiliary derivations, author-checked; no full-target proof. This file is owned by the signed-flux worker. The exact target and its hypotheses remain those in checkpoint.md. The authorized window began 2026-10-25T07:12:16Z and ends13:12:16Z; this document records mathematics, not an assertion of elapsed active time.

Dependencies read in full and hashes checked: bessel_potential_bridge.md (ec1a7315d199f68aac831d57d81caf6d6eebdcc7), bessel_flux_analysis.md (a7265e410a756bed94787358cd61153d9688d909), gaussian_label_potential.md (f9c03c8dd16c92e0b824d567f5297c0e6100ab10), gaussian_matrix_no_go.md (7d4f0886f55050690972ddd86fe6b80ca4a895ea). The procedure mathematical_research_goal.md was read completely.

Throughout d=1, 1<sigma<2, beta=2-sigma, and J_beta is the probability Bessel convolution with multiplier (1+eta^2)^(-beta/2). Write j_beta for its density, and G_m for a Gaussian of variance m.

## SF1 — A sharp small-variance version of the Gaussian potential lower bound

For 0<m<=1, there are constants 0<c_beta<=C_beta<infinity such that

    c_beta m^(beta/2) <= E exp(-Y^2/(2m)) <= C_beta m^(beta/2),
    Y distributed according to j_beta.                       (SF1.1)

Consequently, as pointwise kernels,

    G_m*J_beta >= c_beta m^(beta/2) G_m.                       (SF1.2)

The coefficient comparison Q=G_m(a J_beta mu), P=G_m mu from GLP1 therefore has the stronger lower bound

    Q >= l c_beta m^(beta/2) P,

for every positive finite prior mu and l<=a<=L. No density of the prior is required.

Proof. BP1.1 gives, for 0<|y|<=1,

    j_beta(y)=c_b integral_1^infinity (q^2-1)^(-beta/2) exp(-q|y|)dq,
    b=beta/2, c_b=sin(pi b)/pi.

After z=q|y| this is

    c_b |y|^(beta-1) integral_|y|^infinity
             (z^2-y^2)^(-beta/2) exp(-z)dz.

The integral is bounded above and below by positive beta-dependent constants uniformly for 0<|y|<=1. The lower bound follows by restricting z to[2,3]. For the upper bound split z in(|y|,2|y|) and z>=2|y|. The first part is at most C_beta |y|^(1-beta)<=C_beta, and the second at most C_beta integral_0^infinity z^(-beta)exp(-z)dz<infinity. Thus j_beta(y) is comparable to |y|^(beta-1) on that interval.

For the lower bound in SF1.1, integrate over |y|<=sqrt(m), where the exponential is at least exp(-1/2). For the upper bound, the part |y|<=1 is at most

    C_beta integral_0^infinity y^(beta-1)exp(-y^2/(2m))dy
       =C'_beta m^(beta/2).

The part |y|>1 is at most exp(-1/(2m)), because j_beta has mass one, and this is at most C_beta m^(beta/2). This proves SF1.1. Finally symmetry gives the exact ratio

    (G_m*J_beta)(v)/G_m(v)
       =E[exp(-Y^2/(2m)) cosh(vY/m)]
       >=E exp(-Y^2/(2m)),

proving SF1.2. The positive coefficient inequality follows by a>=l and convolution. This derivation only sharpens a previously established coefficient comparison; it is not an occupation estimate.

## SF2 — Why shrinking Gaussian labels do not immediately close the entropy argument

SF1 changes the scale test in GMN. If a label variance m(h) is allowed to shrink, its guaranteed positive local potential coefficient is of order m(h)^(beta/2)/beta, while the transport/auxiliary matrix balance asks for a coefficient of order m(h)/h. Equating powers gives

    m(h) = h^(2/sigma),
    m(h)^(beta/2) = h^(beta/sigma) = m(h)/h.             (SF2.1)

This is a scale calculation, not a positive matrix construction or an entropy closure. It shows only that the fixed-label hypothesis in GMN cannot be reused to reject every shrinking-label scheme.

Two unresolved costs remain. GLP's proven generalized-KL budget is proportional to 1+beta/m(h), which diverges as h decreases. More fundamentally, a straightforward uniform joint-entropy estimate for G_(m(h))mu as h decreases to zero would concern the original phase-space law, and the repository's forward concentration constructions already exclude that stronger conclusion for the unrestricted class. A successful use of SF2.1 must isolate projected spatial entropy or otherwise retain velocity concentration. Neither step is supplied here.

## SF3 — Absolute mixed-flux bounds for spatial primitives

Let mu be any finite positive measure on R_x times[-R,R]_v, of mass M. Smooth in x by any nonnegative smooth compactly supported probability convolution, if needed; all formulas below then hold classically in x, and their bounds do not depend on that smoothing. Set

    g(x,v)= integral_(y<=x) j_beta(v-u) mu(dy,du),
    F(x,v)= integral_(y<=x) (v-u)j_beta(v-u) mu(dy,du).

Then g_x=J_beta mu is nonnegative, |F|<= (|v|+R)g, and

    integral_R2 |F| |partial_x log g| dx dv
       <= M(2R+E|Y|) <= M(2R+sqrt(beta)).              (SF3.1)

At g=0 interpret the integrand by the nonnegative measure domination; after a positive spatial smoothing one may instead use log(g+epsilon) and let epsilon decrease to zero. The Bessel identity F=-beta partial_v Rg identifies the left side with the absolute mixed entropy flux of the spatial primitive.

Proof. The pointwise ratio bound follows from |v-u|<=|v|+R. Thus |F|g_x/g <=(|v|+R)g_x. Integrating x and v, use v=u+Y and |u|<=R to obtain at most M(2R+E|Y|). BP3 gives EY^2=beta, hence the final inequality. The same argument works for smooth positive spatial kernels and monotone limiting primitives; no equation for mu is needed.

For interval rather than half-line primitives, put

    g_h(x,v)= integral_(x-h<y<=x) j_beta(v-u)mu(dy,du),
    F_h(x,v)= integral_(x-h<y<=x) (v-u)j_beta(v-u)mu(dy,du).

Now |partial_x g_h|<=J_beta mu(x,v)+J_beta mu(x-h,v), so

    integral |F_h| |partial_x log g_h| dx dv
       <=2M(2R+sqrt(beta)).                            (SF3.2)

Both sides are well defined after spatial smoothing, uniformly in its scale, and the proof uses the same ratio bound. If g_h and F_h are normalized by division by h to approximate the original density, the resulting bound is

    integral |F_h/h| |partial_x log(g_h/h)| dx dv
       <=2M(2R+sqrt(beta))/h.                          (SF3.3)

Thus positivity of spatial primitives genuinely controls their mixed flux, but the normalization incurs the critical 1/h loss. This does not prove a uniform flux bound for the original density or the full target.

## Current precise obligation

The full mixed flux must still be controlled using actual physical-time dynamics. SF1 is a sharp positive-potential coefficient estimate and SF3 is a monotonicity-based absolute flux estimate. Neither removes the critical scale loss. An auxiliary-scale argument must preserve spatial concentration information rather than replacing it with a bound on a spatial primitive or an impossible full joint entropy estimate.

## SF4 — A small-mass gain, and its exact normalization obstruction

Fix 0<kappa<min(1,beta/(1-beta)). The endpoint kappa=1 is also allowed when beta>1/2. If nu is supported on[-R,R] and has mass m, then, uniformly for |u|<=R,

    integral (|v|+R) j_beta(v-u)
                  min((j_beta*nu)(v),1) dv
       <= C_(beta,R,kappa) min(m^kappa,1).              (SF4.1)

Proof for m<=1. The density j_beta has an exponential tail and belongs to L^p for every 1<=p<1/(1-beta), by SF1's near-zero estimate. Choose p>1 and r>=1 below that threshold, with r<=p/(p-1), so that r(1-1/p)>=kappa. Holder and min(z,1)^(p/(p-1))<=z^r give

    integral (|v|+R)j_beta(v-u) min(j_beta*nu,1)
       <= C ||j_beta*nu||_r^(r(1-1/p))
       <= C m^(r(1-1/p)) <= C m^kappa.

Such exponents exist for the stated kappa. If beta>1/2, choose conjugate p,r both below1/(1-beta) to obtain the endpoint kappa=1. For m>1 the same integral is at most C by the first moment of j_beta, proving the minimum form.

For a smooth spatial version of mu, write rho(x)=mu_x([-R,R]) and m_delta(x)=integral_(x-delta)^x rho(y)dy. The interval primitives from SF3 satisfy the modified-entropy bound

    integral |F_delta| |partial_x g_delta|/(1+g_delta) dx dv
       <= C integral min(m_delta(x)^kappa,1)
                              [rho(x)+rho(x-delta)]dx.       (SF4.2)

Indeed |F_delta|/g_delta<=|v|+R and
|partial_x g_delta|<=J_beta mu_x+J_beta mu_(x-delta); then apply SF4.1 separately to each endpoint velocity prior. This is an absolute bound, and does not use a PDE.

In particular, if every interval of length delta has rho-mass at most A delta^alpha, then SF4.2 is at most 2CM min(A^kappa delta^(alpha*kappa),1). This conclusion concerns the UNNORMALIZED primitive and log(1+g_delta).

For the normalized approximation p_delta=g_delta/delta, with normalized flux f_delta=F_delta/delta, the exact corresponding estimate is instead

    integral |f_delta| |partial_x p_delta|/(1+p_delta)
       <= (C/delta) integral
              min((m_delta(x)/delta)^kappa,1)
                            [rho(x)+rho(x-delta)]dx.         (SF4.3)

To verify the normalization, write the left integrand as

    (1/delta) (|F_delta|/g_delta)
                  |partial_x g_delta| * g_delta/(delta+g_delta),

and apply SF4.1 to nu/delta. Thus SF4.2 cannot be divided by delta while retaining the same small-mass factor: the entropy threshold changes. Under only m_delta<=A delta^alpha with alpha<1, SF4.3 gives no gain over C M/delta at small delta. In particular an integrability argument based on delta^(-1+alpha*kappa) for the normalized density would be invalid.

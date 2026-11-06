# Fractional pressure pays the high-density part of smoothed CSE transport

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: proved smooth-scope transport estimates and a conditional smoothed
high-density estimate. The same-law fractional-pressure premise and the
true-density occupation interface remain explicit.
Dependency: the exact unregularized CSE4 identity in
compression_cancelled_spread_entropy_20261025b.md.

## CFP1. Positive smoothing gives relative derivative bounds

Let f>=0 and let f_l=eta_l *_x f, where eta_l is a smooth positive
probability kernel with

    |eta_l'|<=l^(-1)eta_l.

For example a normalized multiple of
l^(-1)exp(-sqrt(1+(x/l)^2)) has this property. Then

    |partial_x f_l|<=l^(-1)f_l.

More generally assume a smooth positive f satisfies |f_x|<=A f. Set
m=integral f dv, pi=f/m, b=E_pi V, z=v-b. Direct differentiation gives

    |m_x|<=A m,
    |partial_x pi|<=2A pi,
    |b_x|=|integral (v-b)f_x dv/m|<=A E_pi|z|.     (CFP1.1)

All bounds are pointwise in x. In the mollified case take A=l^(-1).
Spatial convolution commutes with the physical kinetic transport. Its
forward collision source is a positive source mixture of the original
kernels, so their increment-even ellipticity bounds are preserved; no
coefficient derivative is introduced by this convolution.

## CFP2. Exact centered circulation estimate

Fix 0<kappa<1 and N copies. Let R be their centered velocity spread,
P=R^kappa, J=E_(pi^N)P, and Psi=m^(1-kappa)J. Use the precise CSE4
definition eta_x=partial_x pi+b_x partial_v pi. Its integrated transport
derivative is the integral of the signed residual density

    C(x)=-N m^(1-kappa){(m_x/m)E[z_1 P]
                       +E_(pi^(N-1))integral zP eta_x(dv)}. (CFP2.1)

The derivative in eta_x must not be bounded by discarding its b_x term.
Instead integrate that term in velocity and use exchangeability and the
exact Euler identity sum_i z_i partial_(v_i)P=kappa P. This yields

    N E[z_1 P partial_v pi/pi]=-(N+kappa)J.

Consequently CFP1.1 implies

    |C(x)|<=A m^(1-kappa)
              {3N E[|z_1|R^kappa]+(N+kappa)E|z| J}.  (CFP2.2)

Since R<=sum_i|z_i| and kappa<1,

    E[|z_1|R^kappa]<=N E|z|^(1+kappa),
    E|z| J<=N E|z|^(1+kappa).

For the mixed products these follow from Holder and monotonicity of
probability Lp norms. Thus an explicit bound is

    |C(x)|<=A N(4N+kappa)m^(1-kappa)E|V-b|^(1+kappa)
       <=A N(4N+kappa)m^(1-kappa)E|V-W|^(1+kappa),    (CFP2.3)

where V,W are conditionally iid. The final inequality is Jensen applied
to b=E W. Smoothness, adequate moments and justified integrations by parts
are assumed as in CSE4; no new rough-limit passage is asserted here.

## CFP3. The matched pressure exponent and the density threshold

Put p=1+kappa. If the existing fractional-dispersion argument supplies
the actual smoothed pressure budget

    integral dt dx m_l^2 E_(pi_l^2)|V-W|^p<=C_P,

then CFP2.3 gives, for any density threshold H>0,

    integral_(m_l>=H) |C_l(x,t)| dx dt
                   <=N(4N+kappa) C_P/[l H^(1+kappa)]. (CFP3.1)

The pressure uses exactly the same positive spatial smoothing: its
two-copy spatial kernel is eta_l*eta_l reflected if necessary. This is a
positive probability kernel with a bounded antiderivative, so the OPI/FDC
pressure proof applies whenever its velocity exponent p is admissible.
Admissibility must be checked against the actual inverse-drift budget;
it is not asserted here for every sigma,kappa combination. In particular,
the useful comparison concerns regimes where FDC allows beta=kappa.

At H=l^(-1/(1+kappa)), the high-density residual in CFP3.1 is uniformly
pressure-paid. Equivalently, a pointwise adaptive resolution satisfying
l m^(1+kappa)>=1 would pay this residual by fractional pressure.

## CFP4. Initial scope and the density-cutoff extension below

CSE4 gives an identity for the full integrated entropy. Restricting its
residual density to m_l>=H does not by itself produce an entropy identity
localized to that density set. A cutoff depending on m_l introduces
additional continuity/compression terms. CFP5 pays these terms using the
same relative derivative bound. An adaptive l depending on the evolving
density still introduces differentiation terms not treated here.

The estimate for the true, unsmoothed density is also not obtained merely
by letting l decrease to zero, because its controlled threshold grows.
CFP5 uses a direct regularized identity to avoid a hidden homogeneous-kernel
limit. It still does not establish uniform integrability of the true
spatial density.

## CFP5. A direct regularized entropy identity pays the cutoff terms

Choose a fixed smooth nondecreasing chi, zero on [0,1], one on [2,infinity),
with bounded derivative, and set

    F_H(m)=m^(1-kappa)chi(m/H),       H>=1,
    P_epsilon=R_epsilon^kappa-epsilon^kappa,
    J_epsilon=E_(pi^N)P_epsilon.

In particular 0<=P_epsilon<=R^kappa. From the uncentered posterior
transport equation in CSE4, before introducing eta_x, one has exactly

    D J_epsilon=N b_x J_epsilon
       -N(m_x/m)E[z_1P_epsilon]
       -N E_(pi^(N-1))integral zP_epsilon partial_x pi(dv),

where D=partial_t+b partial_x. Combining this with Dm=-m b_x and spatial
integration gives the full transport derivative

    T integral F_H(m)J_epsilon dx
       =integral {[(N+1)F_H-mF_H']b_xJ_epsilon
          -N F_H[(m_x/m)E z_1P_epsilon
                  +E_(pi^(N-1))integral zP_epsilon partial_x pi(dv)]}dx.
                                                               (CFP5.1)

This formula does not use Euler homogeneity, so it has no discarded
epsilon defect. Since |F_H|+|mF_H'|<=C m^(1-kappa)1_(m>=H), CFP1.1 and
the same moment products as in CFP2 give

    |T integral F_H(m)J_epsilon dx|
       <=C_(N,kappa,chi) A integral_(m>=H)
                          m^(1-kappa)E|V-W|^(1+kappa)dx. (CFP5.2)

For A=l^(-1), the time integral is at most
C C_P/[l H^(1+kappa)] whenever CFP3's SAME-LAW fractional pressure is
available. This estimate is uniform in epsilon>0.

## CFP6. Conditional actual smoothed high-density control

Assume that one specified actual retained/killed law simultaneously has:

1. CSE2's original-marginal collision inequality and its moment-paid
   endpoint/tail bounds, with 0<kappa<min(sigma/3,2/3) and sufficiently
   large N;
2. the fractional pressure of exponent p=1+kappa in CFP3 for that same
   law and the same positive spatial smoothing;
3. the moment and approximation bounds needed to integrate the displayed
   smooth identities, uniformly in the actual approximation parameter.

The SAME-LAW requirement is substantive. In particular, one must not
silently identify BCK's q-clock truncation with a construction killed at
physical velocity increments |w|>1. The fractional pressure must be
verified for the retained law used by CSE, or CSE must be transferred to
the pressure law by a separately justified argument.

Collision preserves m before killing. Multiplying CSE2's fixed-mass
concavity argument by chi(m/H)>=0 therefore gives the favorable source

    c F_H(m)E R_epsilon^(kappa-sigma).

The retained tail error is at most C F_H. A constant killing rate Q acts
by -Q m F_H'(m)J_epsilon; its absolute value is bounded by
C Q m^(1-kappa)J_epsilon, already paid by the CSE endpoint/moment bounds.
Those bounds also pay both entropy endpoints uniformly in H and epsilon.
Combining with CFP5.2 yields

    integral dt dx F_H(m_l) E R_epsilon^(kappa-sigma)
                       <=C[1+1/(l H^(1+kappa))].       (CFP6.1)

For each fixed l,H, let epsilon decrease to zero by monotone convergence.
On m_l>=2H the cutoff is one. Writing D_p=E|V-W|^p, Jensen and the
finite-copy spread comparison imply

    m_l^(1-kappa)E R^(kappa-sigma)
                       >=c_N m_l^(1-kappa)D_p^(-(sigma-kappa)/p).

Minimizing this term plus m_l^2 D_p over D_p>0 gives the density power

    q=[p(1-kappa)+2(sigma-kappa)]/[p+sigma-kappa]
      =(1+2sigma-2kappa-kappa^2)/(1+sigma)>1.      (CFP6.2)

Consequently the precise conditional conclusion is

    integral_(m_l>=2H) m_l^q dx dt
                        <=C[1+1/(l H^(1+kappa))].     (CFP6.3)

All constants may depend on the stated structural parameters and common
moment/pressure bounds, but not on l,H,epsilon or the approximation index.
In particular the high-density part above 2l^(-1/(1+kappa)) has a uniform
Lq bound. This is a genuine density-cutoff entropy estimate, conditional
on the matched collision/pressure hypotheses just listed.

## CFP7. What follows quantitatively, and what still does not

The low-density part satisfies
integral_(m_l<2H)m_l^q<=C H^(q-1), by total mass. Optimizing H in CFP6.3
at H=l^(-1/(q+kappa)) gives the smoothed negative-regularity estimate

    integral m_l^q dx dt<=C l^(-(q-1)/(q+kappa)), 0<l<=1. (CFP7.1)

This is weaker than a uniform Lq estimate as l decreases to zero. In
particular singular measures of sufficiently large spatial dimension can
remain below the growing cutoff at their natural smoothing scales. No
uniform-integrability or exact-target conclusion follows from CFP6.3
alone. The next positive obligation is to verify the same-law pressure
premise and determine whether a scale-adaptive entropy or additional
actual-law persistence estimate can turn the cutoff control into true
occupation control.

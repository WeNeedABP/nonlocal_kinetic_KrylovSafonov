# Single-focus endpoint segregation has an integrable concentration clock

Date: 2026-10-29. Author: /root.
Status: proved sharpening of the explicit KES/KPD construction;
independent review requested. No unrestricted density theorem is claimed.

Complete inputs read for this argument:

- ../2026-10-28-window/label_rigidity_kes_preterminal_density.md,
  KPD1--5, Git blob bac3f28fb2bf60e03106447e04b040a702f38573;
- ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  PTC1--6, Git blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

The KES actual nonkinetic antecedent and kinetic lift were also read in
the present window. KPD already proves smooth positive spatial densities
before T and rules out an all-time spatial tag for those particular laws.
The new point below is an INTEGRABLE upper bound THROUGH the singular
endpoint, using the quantitative terminal concentration in PTC. It is
not a new discovery of the preterminal overlap.

## KPC1. Statement in the precise single-focus construction

Work in d=1. Fix the original KES/KPD construction with terminal time T,
period P, and its smooth compactly supported initial product density
h(x)g(v). Retain the actual nonkinetic path choices, independent initial
velocity sampling, and integer-lift sampling of KPD2 exactly.

For each of its two tagged kinetic laws let p_i(t,x), 0<=t<T, be the
conditional spatial probability density supplied by KPD2.2. There are
C<infinity and beta in (0,1), with beta depending only on the fixed
stable ellipticity and order, such that

    ||p_i(t,.)||_infinity <= C,                    0<=t<=T/2,
    ||p_i(t,.)||_infinity <= C (T-t)^(beta-1),     T/2<=t<T.
                                                               (KPC1.1)

C also depends on T,P,h,g. The same bounds hold for every fixed mixture
of the two tagged laws. In particular

    integral_0^T ||p_i(t,.)||_infinity dt < infinity.       (KPC1.2)

The spatial occupation therefore belongs to L^q(dt dx) for every

    1<=q<1+1/(1-beta).                                   (KPC1.3)

The upper endpoint exceeds two. In particular its L2 norm is finite
on the WHOLE interval up to the singular endpoint, and

    integral_(T-delta)^T integral_R p_i(t,x)^2 dx dt
                                          <=C delta^beta. (KPC1.4)

The endpoint law itself can remain purely singular as in KES. A single
deterministic endpoint has zero occupation time, so these conclusions
do not contradict its singularity or the fixed-endpoint entropy failure.

## KPC2. Exact formula and finite real-lift index set

Use KPD's notation. The unshifted starting representative r is uniform
on [0,P), and Y is its actual nonkinetic path. Independently sample v
with density g, and then sample N with conditional probabilities
P h(r+NP-Tv). Put c=T-t and

    A_t=Y_(tau(t))-c integral_0^t (T-u)^(-1)dY_(tau(u)).

The exact kinetic position is X_t=A_t+NP-cv. Its density is

    p_i(t,x)=E_i sum_(n in Z) (P/c)
          g((A_t+nP-x)/c)
          h(r+nP-T(A_t+nP-x)/c).                         (KPC2.1)

Let supp(g) be contained in one fixed interval G of finite positive
length D_g, and similarly bound supp(h). If a term is nonzero, then
r+nP lies in supp(h)+T supp(g). Since r lies in [0,P), all possible
n belong to ONE fixed finite set F. This is stronger than a bound
depending on the realized path or on x; no random lift index is
discarded.

Bound h and g by their suprema and keep the necessary condition
(A_t+nP-x)/c in G. This gives

    p_i(t,x) <= (P/c)||h||inf||g||inf
                 sum_(n in F) P_i(A_t in x-nP+cG).       (KPC2.2)

Correlation between r and A_t causes no problem: h was bounded above,
and the remaining event uses only A_t and the fixed n. No independence
between them is asserted.

## KPC3. Terminal concentration improves the apparent 1/c singularity

KPD4 identifies (A_t,V_t^0), where
V_t^0=int_0^t(T-u)^(-1)dY_(tau(u)), as an ACTUAL full stable kinetic
law on [0,T], with initial position r and velocity zero. Its original
ellipticity constants are unchanged. Apply PTC5 to its spatial projection
with a=1,b=0. The operational horizon is

    int_0^t (t-s)^sigma ds = t^(sigma+1)/(sigma+1).

Thus, uniformly in the center z, for t in [T/2,T] and 0<l<=1,

    P_i(|A_t-z|<=l) <= C_T l^beta.                       (KPC3.1)

If necessary decrease the structural PTC exponent to make 0<beta<1.
Larger radii are absorbed by increasing C_T. The estimate is valid for
each actual tagged antecedent separately and requires no endpoint
density or Markov uniqueness.

Every interval x-nP+cG has length c D_g. Insert (KPC3.1) in (KPC2.2)
and sum over the fixed finite F. The result is C c^(beta-1). For
t<=T/2 use KPD3's original finite-sum 1/c bound, since c>=T/2.
This proves (KPC1.1).

The distinction is useful: bounded density of the initial independent
velocity gives the factor 1/c; genuine stable concentration of the
remaining kinetic coordinate supplies c^beta. Neither factor alone
would prove the new integrability through T.

## KPC4. Density powers and the two pathwise clocks

Since p_i(t,.) has mass one,

    integral p_i(t,x)^q dx <= ||p_i(t,.)||inf^(q-1).

The endpoint time integral converges exactly for the open range
(1-beta)(q-1)<1. Taking q=2 gives (KPC1.4). There is no assertion
at the limiting exponent or of a bounded endpoint density.

Let rho be either p_i or a fixed mixture, define rho(T,x)=0, and let
B=int_0^T ||rho(t,.)||inf dt<infinity. For EVERY measurable real path
x(t), the deterministic pointwise bound gives

    integral_0^T rho(t,x(t))dt <=B.                       (KPC4.1)

Also, for every epsilon>0 and every probability Gaussian phi_epsilon,

    rho(t,.)*phi_epsilon <= ||rho(t,.)||inf.

Consequently, for the actual path X and any sequence epsilon_n down
to zero,

    sup_n integral_0^T
             (law(X_t)*phi_epsilon_n)(X_t)dt <=B,         (KPC4.2)

where law(X_t) is the same conditional law or mixture used to define
rho. These are the self-density and Gaussian collision clocks in PCC2
and PCC3, with a deterministic bound, not merely a finite mean.

Thus the explicit KES endpoint-segregating laws do not furnish a
countertest to the pathwise-clock premise. Their stronger unweighted
L2 occupation estimate already suffices for the inherited rank test
if its impossible spatial-label hypothesis were added. KPD had already
shown directly that the spatial tag is absent before T.

## KPC5. Exact limits of the conclusion

This calculation uses the literal independent-velocity/integer-lift
factorization in KPD2. It cannot be applied to an arbitrary first-receiver
descendant by treating its later noise as independent of the fresh
velocity. That independence is generally lost when the future kernel
depends on the whole kinetic state.

It also treats one simple focal zero c=T-t. It gives no uniform estimate
for a family with increasingly many refocusings or shrinking source
scales, and no assertion for a more complicated correlated cascade.
Its scalar spatial concentration exponent alone does not give the same
integrability in higher dimensions.

The target-relevant remaining question is whether the solution-selected
first-product-source law has a finite pathwise collision clock without
this special factorization, or whether an actual multi-focus law can
violate that premise. The exact Holder target remains unresolved.

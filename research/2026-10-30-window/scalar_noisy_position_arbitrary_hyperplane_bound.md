# Arbitrary measurable velocity hyperplanes after Gaussian position observation

Date: 2026-10-30. Author: /root/scalar_defect.
Status: new actual-law quantitative candidate; independent audit requested.
No regularity is required of the observed normal or center. The price
is a positive spatial observation scale epsilon, with its exact loss
retained in the conditional covariance and density conclusions.

The Gaussian is an independent static observation only. It does not
change the actual kinetic dynamics or replace any part of their noise.

## NGB1. Hypotheses and statement

Let d>=1, 0<sigma<2, and let (X,V) be an existing conservative actual
kinetic law with X'=V, cadlag V, no continuous velocity martingale,
zero symmetric-truncation drift and predictable increment-even jump
compensator k_t(w)|w|^(-d-sigma)dw dt, where

    0<lambda<=k_t(w)<=Lambda.

Arbitrary retained past dependence and arbitrary initial laws are
allowed. Fix 0<t_0<T<infinity. Let theta>0 be the structural scalar
projection exponent of PTC, so conditionally after any past time s,

    P(|e.V_(s+h)-a|<=r | F_s)
       <=C min(1,(r/h^(1/sigma))^theta)              (NGB1.1)

for every F_s-measurable unit vector e and scalar a. Set

    p=1+sigma,       gamma=1/p,       beta=sigma/p,
    zeta=theta sigma/(theta+sigma)>0.               (NGB1.2)

Let G be an independent standard Gaussian in R^d. For deterministic
t in [t_0,T] and epsilon>0 define Y=X_t+epsilon G. For EVERY Borel
unit vector field n:R^d->R^d and Borel scalar c:R^d->R, one has

    P(|n(Y).V_t-c(Y)|<=r)
      <=C min(1,(r/epsilon^gamma)^zeta)             (NGB1.3)

whenever 0<epsilon<=min(1,(t_0/2)^(1/beta)). Constants depend only
on the structural parameters. No continuity, bound on c, initial
moment, phase density or conditional velocity density is assumed.
The fields may depend on t and epsilon; the estimate is uniform in them.

The same conclusion holds with additional uncompensated receiving
resets of predictable total rate <=Q<infinity, with C also depending
on this fixed Q. Their mark distribution may be arbitrary, without
moments. No other continuous velocity drift is added.

## NGB2. Critical displacement moment and a joint Gaussian comparison

Condition on F_s at s=t-h, and put x_c=X_s+h V_s. The actual stable
maximal tail estimate gives

    P(|X_t-x_c|>u | F_s)
        <=min(1,C h^(1+sigma)u^(-sigma)).           (NGB2.1)

Since beta=sigma/(1+sigma)<min(1,sigma), integrating this tail gives

    E[|X_t-x_c|^beta | F_s]
        <=C h^(beta(1+1/sigma))=C h.               (NGB2.2)

No moment of X_s or V_s is taken. Their full free-flight contribution
was included in x_c.

Define the comparison observation Y_0=x_c+epsilon G, using the same
independent G. Conditionally on the entire actual future path, V_t is
unchanged and only a Gaussian mean is translated. The Gaussian L1
translation inequality therefore proves, conditionally on F_s,

    TV(Law(V_t,Y | F_s),Law(V_t,Y_0 | F_s))
       <=C E[min(1,|X_t-x_c|/epsilon) | F_s]
       <=C epsilon^(-beta) h.                      (NGB2.3)

This comparison is valid despite arbitrary dependence between V_t
and X_t-x_c: one first retains their whole joint law and compares the
conditional Gaussian densities. Only G is independent.

Under the second joint law, Y_0 is independent of the future V_t
conditionally on F_s. Integrate (NGB1.1) over Y_0, with e=n(Y_0) and
a=c(Y_0). This gives for arbitrary observed fields

    P(|n(Y).V_t-c(Y)|<=r | F_s)
       <=C r^theta h^(-theta/sigma)
                         +C epsilon^(-beta)h.      (NGB2.4)

The PTC inequality is uniform over every fixed normal and center;
integrating an independent auxiliary observation requires no continuity
of these fields and no exceptional-normal selection argument.

## NGB3. Exact optimization and bounded resets

For 0<r<=epsilon^gamma put rho=r/epsilon^gamma and choose

    h=epsilon^beta rho^zeta.

Then h<=t_0/2. The two terms in (NGB2.4) are both at most C rho^zeta,
because beta/sigma=gamma and

    theta-zeta theta/sigma=zeta.

Averaging the conditional estimate proves (NGB1.3). For larger r the
probability bound one suffices.

For the bounded-reset version, isolate the original stable component
M, whose predictable row still satisfies the stated bounds even when
it depends on reset history. On [s,t] define the proxy velocity
V^0_u=V_s+(M_u-M_s) and its free integral X^0. On the event of no reset
in this interval, (V^0,X^0) agrees with (V,X) there. The probability
of any reset is at most Qh, conditionally on F_s.

Apply the preceding PTC and displacement calculations to the proxy;
it is an existing pure-jump stable-characteristic process, not a law
obtained by conditioning on no reset. The event comparison adds at
most Qh to (NGB2.4). At the displayed h,

    Qh=Q epsilon^beta rho^zeta<=Q rho^zeta.

This proves the extension without a no-reset independence assertion
or a moment assumption for the reset marks. The stable and reset
components and their truncation conventions remain explicit.

## NGB4. An unconditional covariance tail for the spatially blurred occupation

Let tau<=T be a stopping time such that |V_t|<=B during t<tau, with
the true stopped endpoint retained in current identities. Let

    rho(dt,dx,dv)=E[1_(t<tau)delta_(X_t,V_t)]dt,
    rho_epsilon(dt,dy,dv)
        =int Gaussian_(epsilon^2)(y-x)rho(dt,dx,dv)dy,
    mu_epsilon(dt,dy)=f_epsilon(t,y)dt dy.

On J=[t_0,T], disintegrate rho_epsilon by (t,y), and let C_epsilon
be its ordinary conditional velocity covariance. It is finite because
the pre-stop velocities are bounded. Values where f_epsilon=0 may
be assigned arbitrarily.

For 0<kappa<=1 put

    E_kappa={det C_epsilon<kappa epsilon^(2d gamma)}.

Choose a measurable minimum-eigenvalue unit normal n_epsilon(t,y)
and the corresponding conditional-mean center c_epsilon(t,y). Such
choices are Borel for finite symmetric matrices, after selecting a
representative on the completed finite measure space. On E_kappa,

    E[|n_epsilon.V-c_epsilon|^2 | t,y]
       <=kappa^(1/d)epsilon^(2gamma).

Take r=sqrt(2)kappa^(1/(2d))epsilon^gamma. At least half of each
conditional fiber on E_kappa lies in its radius-r slab, by Chebyshev.
The slab mass of the stopped observation is at most that of the full
actual law. Apply (NGB1.3) and integrate t. For sufficiently small
kappa, and then for all kappa<=1 by changing C, this yields

    mu_epsilon(J intersect E_kappa)
       <=C kappa^delta,        delta=zeta/(2d)>0.    (NGB4.1)

The Chebyshev factor multiplies mu_epsilon(E_kappa) and is absorbed
as one half; replacing it prematurely by the total mass would give
a weaker exponent. The estimate is uniform in the stopped law, the
observation scale and the entirely measurable conditional normal.

This is a tail for C_epsilon at the scale epsilon^(2gamma). It is
not a scale-independent tail for the unsmoothed conditional covariance.

## NGB5. Compensated integrability retains an explicit epsilon loss

Use PWI's weighted moment matrix of the COMPLETE stopped occupation,

    M=integral exp(-|v|^2)(1,v) tensor (1,v)rho(dt,dx,dv).

Its finite row-divergence bound D includes both true endpoint measures.
Convolve only the spatial coordinate with the Gaussian. The resulting
positive matrix field M_epsilon has

    Div M_epsilon=(Div M)*_x Gaussian_(epsilon^2),
    ||Div M_epsilon||<=D.                            (NGB5.1)

This is an exact convolution of matrix measures, not a generator claim
for a changed process. The PWI/Serre theorem applies to M_epsilon.
On the bounded pre-stop velocity region its determinant is bounded
below by a constant depending on B times
f_epsilon^(d+1) det C_epsilon. Consequently

    int f_epsilon^((d+1)/d)
                         (det C_epsilon)^(1/d)<=C_B D^((d+1)/d).
                                                               (NGB5.2)

The integral can first be taken over all spacetime; restricting its
bound to J introduces no uncomputed cutoff trace. Combining the
nondegenerate-region estimate from (NGB5.2) with (NGB4.1), for every
Borel A subset J x R^d of finite volume, gives

    mu_epsilon(A)
      <=C kappa^delta
        +C epsilon^(-2d gamma/(d+1))
                    kappa^(-1/(d+1)) |A|^(1/(d+1)). (NGB5.3)

In particular, with

    nu=delta/[(d+1)delta+1]>0,

optimization yields

    mu_epsilon(A)
      <=C min(1,(|A|/epsilon^(2d gamma))^nu),        (NGB5.4)

with the fixed total-mass/time normalization absorbed into C.

One also obtains a strong power below the weak endpoint. For every

    1<q<1+delta/(1+d delta),

the tail (NGB4.1) gives the negative determinant moment needed to
combine with (NGB5.2) by Holder, and hence

    int_(J x R^d) f_epsilon^q
                <=C_q epsilon^(-2d gamma(q-1)).     (NGB5.5)

For clarity, write a=d(q-1) and b=a/[d(1-a)]. The range of q is
exactly b<delta and a<1. Split the integrand as

    [f_epsilon^((d+1)/d)(det C_epsilon)^(1/d)]^a
    [f_epsilon(det C_epsilon)^(-b)]^(1-a).

The determinant powers cancel. Integrating its tail gives
int f_epsilon(det C_epsilon)^(-b)<=C_b epsilon^(-2d gamma b).
Holder and (NGB5.2) now give the power in (NGB5.5), including its
dependence on epsilon.

## NGB6. Precisely what remains open

NGB1 is an actual-noise estimate for arbitrary Borel normals and centers
of a NOISY position observation. The whole lower stable bound enters
through PTC, and the upper bound enters through the displacement moment.
The same-time observation Gaussian is indispensable in the proof.

As epsilon decreases to zero, the covariance scale in (NGB4.1) also
decreases to zero, and the density bounds in (NGB5.4)--(NGB5.5) diverge.
Thus these statements do not imply a density, uniform integrability,
nonflat conditional velocity law or graph exclusion for the original
unsmoothed projected occupation. A further estimate must remove or
offset that explicit scale loss before this can close PSH/PWI or the
conserved spatial-label problem.

Targeted inheritance check: PTC
research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, read fully;
PWI projected_weighted_compensated_integrability_20261027a.md,
1d762b3b0f152ea96e8d4ef8a0125599f144223c, read fully;
CAO 8239f5ca07a37993f6f6de34bf1954e6c64848a8, CMC
7419e3262c72e7e0e2c06511bed65bb75acb0daf, ROG
c27b73d6a123b85cdb4f1ffd6ca8be27e54f559f and ZNB
ce09bb668a9ebf93d3526d4e5c8dc485928b64bf were read for overlap.
ZNB supplies the same Gaussian-translation tool for a different
noisy-label comparison; none of those statements was an arbitrary
observed-hyperplane bound of the form (NGB1.3).

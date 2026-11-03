# Integrating the broad velocity channel removes its first-order spatial response

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary frozen-response estimate; independent audit
requested. It strengthens BVC11 but supplies no sign for the full kinetic
balance and no missing characteristic trace by itself.

Use BVC's notation and hypotheses: a finite hidden measure of mass at
most one, binary I, |V|<=R, S arbitrary, independent observations

    Y=S+N_a,       Z=V+N_c,
    theta(y)=E[I|Y=y],       Theta(y,z)=E[I|Y=y,Z=z],
    E(y,z)=Theta(y,z)-theta(y),
    delta=R c^(-1/sigma)<=delta_0.

The hidden increment row K_H is even and at most Lambda nu. It may
depend on every hidden mark, including I. Auxiliary noises are independent
of that hidden state and row. Physical increments act in the observed
coordinates as (h w,w). All marks, including actual exit-sized marks,
remain in the frozen response.

## SOR1. The velocity-averaged perspective error is quadratic in delta

The difference of full and projected information perspectives is

    F_I(y,z)=2(I-theta(y))E(y,z)-E(y,z)^2.             (SOR1)

For a fixed hidden velocity v with |v|<=R, define

    phi_(I,v)(y)=integral p_c(z-v)F_I(y,z)dz.

We claim the stronger bound

    |D_y^j phi_(I,v)(y)|<=C delta^2 a^(-j/sigma),
    j=0,1,2,                                         (SOR2)

uniformly in y,I,v. No averaging over the hidden row is needed.

Here is the cancellation. Use the centered likelihood

    l_v(z)=p_c(z-v)/p_c(z)-1,
    beta(y,z)=E_y l_V(z),
    C(y,z)=E_y[I l_V(z)]-theta(y) beta(y,z).

Then E=C/(1+beta), all y derivatives through order two of beta and C
are O(delta a^(-j/sigma)), and

    integral p_c(z)C(y,z)dz=0                        (SOR3)

for every y. The same zero identity holds after those y derivatives;
the BVC relative derivative estimates justify differentiation under the
integral. Therefore

    integral p_c(z-v)E(y,z)dz
       =integral p_c(z)[l_v(z)-beta(y,z)]E(y,z)dz.    (SOR4)

Both factors on the right are O(delta), with their stated y derivatives.
This proves an O(delta^2) bound with the same derivative scale. Likewise
the averaged E^2 and its first two y derivatives are O(delta^2).
Multiplying by I-theta and using its relative derivative bounds proves
SOR2. The identity uses the ORIGINAL p_c law at the fixed hidden v;
it does not average the physical coefficient or replace it by a common
projected row.

## SOR2. Separate the two pure generators and the mixed increment

Put

    l_x=h a^(-1/sigma),       l_v=c^(-1/sigma).

For each w the centered full increment of F has the exact decomposition

    Delta_(h w,w)^2 F
      =Delta_(h w,0)^2 F+Delta_(0,w)^2 F+C_+(w)+C_-(w),

where

    C_+(w)=F(y+h w,z+w)-F(y+h w,z)-F(y,z+w)+F(y,z),

and C_- is the analogous expression with both signs reversed.

After integrating the pure spatial term against p_c(z-v), SOR2 and
evenness of K_H bound its generator by

                    C Lambda delta^2 l_x^sigma.

The pure velocity term still has the BVC derivative bound and contributes
at most C Lambda delta l_v^sigma. For the mixed rectangle, BVC's mixed
derivatives and amplitude bound give

    |C_+(w)|+|C_-(w)|
       <=C delta min(1,l_x|w|)min(1,l_v|w|).          (SOR5)

Indeed when both increments are small use the mixed second derivative;
when exactly one is small use the corresponding first derivative on
the two edges; when both are large use the amplitude bound.

Define the exact radial quantity

    I_sigma(b,d)=integral_0^infinity
           min(1,b r)min(1,d r) r^(-1-sigma)dr.

If b>=d>0, splitting at 1/b and 1/d gives

    I_sigma(b,d)<=C_sigma b^(sigma-1)d,     1<sigma<2,
    I_1(b,d)<=C d[1+log(b/d)],
    I_sigma(b,d)<=C_sigma d^sigma,         0<sigma<1. (SOR6)

These include all large marks. The estimates are not obtained by
discarding the region where a receiving velocity exceeds R.

Integrating also in the independent spatial noise and hidden measure
proves the full-response difference bound

    |T_K,full-T_K,projected|
      <=C Lambda[delta^2 l_x^sigma
                    +delta l_v^sigma
                    +delta I_sigma(l_x,l_v)].       (SOR7)

If l_x<l_v, symmetry in SOR6 gives the corresponding bound with the
arguments exchanged. SOR7 itself has no ordering assumption.

For a smooth spatial cutoff chi_Q(y), apply the same proof to chi_Q F.
In SOR7 replace l_x by

                    h(a^(-1/sigma)+Q^(-1)).

The pure spatial averaged perspective remains O(delta^2), now with
the product derivative scales. Thus the improved cancellation preserves
the matched cutoff; it does not introduce an unrecorded first-order
delta cutoff error.

## SOR3. Macro spatial noise: all-order quantitative improvement

At a=B h^sigma, with B fixed, l_x=B^(-1/sigma) is a fixed constant.
For c sufficiently large and R>=1, SOR7 implies

    |T_K,full-T_K,projected|
       <=C Lambda R^2 c^(-2/sigma),                 1<sigma<2,

       <=C Lambda[R^2 c^(-2)+R c^(-2)log(e+c)],     sigma=1,

       <=C Lambda[R^2 c^(-2/sigma)
                            +R c^(-1-1/sigma)],    0<sigma<1. (SOR8)

For fixed R these improve BVC11's O(delta) response error. In the
subunit-order case the large-mark mixed term R c^(-1-1/sigma) is real
in this estimate and is retained. It must not be replaced by delta^2
without another argument. Fixed Q cutoffs only change the constants
on a bounded h interval.

The energy comparison in BVC8 was already quadratic in delta. SOR8
now pays the ENTIRE hidden-row response comparison at a compatible
second-order scale above sigma=1, and with the explicit retained
large-mark correction below sigma=1.

## SOR4. A compatible growing-radius, fixed-amplitude scale choice

This section records an interface, not a new directed-balance theorem.
Let L=log(1/alpha), restrict h to [alpha^p0,H] for a fixed p0>0,
and choose a true velocity exit radius and one velocity-noise amplitude
constant across this h interval by

    R^sigma=L^r,       c=L^p.

For every 0<sigma<2 there are r>0 and p<1 satisfying

    p>r+sigma/2,
    p>(sigma+r)/(sigma+1) if sigma<1.              (SOR9)

Choose r small enough, then p between the displayed maximum and one.
At sigma=1 choose the first inequality strictly; it also absorbs the
logarithm in SOR8. In particular delta tends to zero. Since the h
interval has logarithmic length O(L), the BVC energy error and the
SOR8 entire-response error, integrated against dh/h, tend to zero.
The actual exit probability is O(R^(-sigma))=O(L^(-r)) under the
usual compact initial velocity and stable upper bound.

The same scale is compatible with the original-profile receiver. For
the stable velocity density q_c, q_c<=C c nu. Remove the one finite
channel J_c=(eta_0/c)q_c, with eta_0 fixed sufficiently small. Its
rate is eta_0/c and its likelihood is bounded uniformly in c>=1.
The original first-event calculation gives receiver deficit at most
C c alpha, while the removed live drift is still O(alpha), since
its rate multiplies that deficit. Thus FCT's full-observer lower trace
at h=alpha^p0 is at most

                         C c/L+o(1)=C L^(p-1)+o(1). (SOR10)

For the designed macro observer in original phase coordinates,

    (Y-hZ,Z)=(X+h(B^(1/sigma)G_x-N_c),V+N_c),

the reference spatial delta-moment is O(1+c^(delta/sigma)). Its noise
error at h=alpha^p0 is exponentially small in L times a power of L,
so SOR10 is valid. This is only the stated lower-diagonal trace:
fixed-positive-h risk estimates with constants independent of the
growing c do NOT follow from it. The channel and Q law are fixed over
the h interval for each alpha but change as alpha changes; every later
live-profile use must retain the paid removed drift and the actual
residual row K-J_c.

The available small energy/response errors do not determine the sign
of the original macroscopic current or remove the positive spatial-noise
production. Those remain separate obligations.

Inputs: BVC at `f9866cb6fa3267a1dc5cacfbf70ccd098d9c7f33`, sections 1--3,
and FCT at `e9240dbe4cbc5eade82ad788474baa19c93cfbb6`, sections 1--4.

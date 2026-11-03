# A free kinetic copy with initial macroscopic vertical noise

Date: 2026-11-03. Author: `/root/copy_current`, following `/root`'s
specific smoother proposal. Status: complete auxiliary construction and
fixed-horizon response limit; independent audit requested.

This is a positive free kinetic semigroup started from a purely vertical
probability law. It has zero spatial trace and a nonzero velocity trace.
It avoids SSD1's ZERO FULL INITIAL TRACE hypothesis. Its broad-noise
limit retains the natural outgoing response, including that response's
coefficient covariance; it does not create a favorable sign.

## MIF1. Exact positive kernel and exact free-copy equation

Let L be an isotropic symmetric sigma-stable velocity process with
generator A L_v, A>0 fixed. Let G_0 have independent stable velocity law
p_c, with exponent c|eta|^sigma. Define

    G_h^v=G_0+L_h,
    G_h^x=-hG_0-integral_0^h L_s ds.                 (MIF1)

For h>0 the joint density g_h^c is the standard reflected free density
g_h^0 convolved with the singular law of (-hG_0,G_0). Its characteristic
function is

    exp[-A integral_0^h |eta-r xi|^sigma dr
                             -c|eta-h xi|^sigma].    (MIF2)

The law is exactly the free reflected kinetic process started from
delta_(x=0) times p_c(v)dv. Differentiating the exponent along
partial_h+xi dot partial_eta gives A|eta|^sigma; the c term cancels
identically. Equivalently,

    (partial_h-v dot grad_x)g_h^c=A L_v g_h^c,
    g_0^c=delta_(x=0) tensor p_c.                    (MIF3)

All terms are justified distributionally by the explicit characteristic
function, and classically for h>0 by the standard free kernel. The
same PDE also follows directly from the actual positive process MIF1.
No signed auxiliary density or alpha-dependent kernel replacement is
involved.

Use the observer O_h=(X_t+G_h^x,V_t+G_h^v) on an actual law with X'=V
and full predictable even row K. For the immutable initial binary label,
the standard full-copy calculation therefore gives EXACTLY

    (partial_t-partial_h) E_c(t,h)=T_(K-A nu),c(t,h) (MIF4)

before actual killing, with its genuine signed information exit measure
subtracted when a law is killed. The KERNEL at h=0 gives the observation
(X_t,V_t+G_0). Its positive-h INFORMATION trace cannot in general be
identified with that observation by weak convergence alone. Correlated
shrinking noise can retain extra information. For example, if X=0 and
I labels two distinct deterministic velocities, then
(O_h^x+hO_h^v)/h=V+B_h/h recovers I as h decreases to zero, whereas
V+G_0 alone has positive binary uncertainty.

For the intended application I is a spatial tag at almost every
observation time. In that case the actual positive-h face IS the full
label information: approximate the bounded spatial tag by continuous
functions in L2 of its fixed spatial law and use O_h^x->X in probability
for each fixed c. Bounded convergence then pays the time-integrated
trace. Otherwise the actual positive-h conditional-variance trace must
be retained, rather than inferred from the weak kernel trace.

The kernel has no SSD3 subtraction of order c/h from the physical floor.
Conversely it does not satisfy SSD1's zero-full-trace premise, so this
observation does not contradict SSD's obstruction under that premise.

## MIF2. The initial noise cancels from the natural outgoing statistic

Apply the invertible output transform

    Y=O_h^x+hO_h^v,
    Z=O_h^v.

It gives

    Y=X_t+hV_t+B_h,
    Z=V_t+L_h+G_0,
    B_h=hL_h-integral_0^h L_s ds.

The pair (B_h,L_h) is independent of the original law. Its first marginal
is isotropic stable with exponent

                  a(h)=A h^(1+sigma)/(1+sigma).      (MIF5)

Thus Y is precisely OCP's natural outgoing observation, independently
of c. The noise B_h and L_h are generally dependent; treating them as
independent would give the wrong joint posterior. Adding G_0 is an
independent channel only in the second coordinate after this transform.

Let E_Y be the immutable-label information from Y. Data processing gives

    E_Y<=E_c<=E I,
    r_c<=r_Y.                                       (MIF6)

The inequality holds for finite unnormalized alive measures as well.
There is no requirement of a phase density or a global velocity moment.

## MIF3. Broad initial velocity noise: rigorous fixed-h information limit

Rescale the second output to Z/c^(1/sigma), an invertible deterministic
map which preserves information. Write k_h(b,l) for the joint density
of (B_h,L_h), and S=X+hV. Conditional on a hidden state (S,V,I), the
rescaled observation density is

    k_(h,c;S,V)(y,z)
      =integral k_h(y-S,l)
                 p_1(z-(V+l)c^(-1/sigma))dl.        (MIF7)

For every fixed h>0, y,z,S,V this tends to

                       p_(a(h))(y-S) p_1(z).

The proof is dominated convergence: p_1 is bounded and continuous,
and integral k_h(y-S,l)dl=p_(a(h))(y-S). The same convergence holds
after integration against each finite hidden tagged measure; the
stable spatial density is uniformly bounded. The tagged total masses
are unchanged, so Scheffe's lemma gives L1 convergence of each tagged
output density. Consequently

                         E_c(t,h)->E_Y(t,h)         (MIF8)

at every frozen prior and h>0. The quadratic risk perspective is
Lipschitz in its two tagged densities. This proof needs no global first
moment of L_h and therefore covers sigma<=1.

When |V|<=R one can alternatively quantify the density comparison by
the stable translation bound

    ||p_1(.-u)-p_1||_1<=C min(1,|u|).

For any 0<beta<min(1,sigma), integration in MIF7 gives a total variation
error at most

                 C_beta c^(-beta/sigma)(R^beta+h^(beta/sigma)).

This uniform frozen information bound is not a derivative bound and
is not used to pass a current without the next argument.

## MIF4. The entire physical-row response converges to the outgoing one

Keep a frozen hidden row j_H even and bounded by Lambda nu. Its full
response acts on the observation by the physical velocity displacement
(0,w), equivalently (h w,w) in (Y,Z). In rescaled coordinates it acts
by (h w,c^(-1/sigma)w).

For each fixed w the two translated tagged kernels in this centered
response converge in L1 by the argument of MIF3 and continuity of L1
translations. For domination near w=0, use the standard free copy's
L1 second velocity derivative bound

    ||D_v^2 g_h^0||_1<=C h^(-2/sigma).

Convolution with the probability law of (-hG_0,G_0) preserves this
bound. The output linear transformation preserves L1 norms with its
Jacobian included. Hence the centered response kernel has norm at most

                    C min(1,|w|^2 h^(-2/sigma)),     (MIF9)

uniformly in c. Its integral against Lambda nu is C Lambda/h.
Dominated convergence in w and the hidden finite measure therefore
gives L1 convergence of the uncolored and colored response densities.
The limiting response translates only Y by h w and keeps the independent
p_1(z) factor.

The posterior b_c in the rescaled output converges pointwise to b_Y(y),
because the tagged density convergence in MIF3 is pointwise and their
limiting sum is positive for a nonzero hidden measure. Boundedness
0<=b_c<=1, the L1 response convergence, and dominated convergence against
the limiting response densities now justify the perspective pairing.
Thus

                  T_(j_H),c(t,h)->T_(j_H),out(t,h)  (MIF10)

for every fixed h>0 and every frozen finite hidden law. This is the
ENTIRE current, including coefficient covariance. It is not just a
formal passage of a bounded posterior or of its entropy value.

The bound C Lambda/h also pays integration over any fixed strip
h_0<=h<=H and any finite physical time interval. Passing to h=0 needs
the actual microscopic budget; it does not follow from fixed-h
convergence alone. In particular broad initial noise does not produce
a factor 1/c in the physical-row response: its outgoing component is
unchanged and survives in MIF10.

## MIF5. Distinguish the two velocity directions and their energies

The original physical velocity direction is (0,w), or (h w,w) in the
outgoing coordinates. The direction of changing G_0 is instead
(-h w,w), or (0,w) in the outgoing coordinates. They are different.

For the second direction, the independent initial p_c channel has the
ordinary isotropic score C/c. Its information dissipation therefore
satisfies

    D_initial,c=-partial_c E_c<=C r_c/c<=C/(4c).     (MIF11)

It vanishes as c tends to infinity. This says nothing comparable about
the first direction. At fixed h, the physical unit-row response is
exactly minus the physical Dirichlet energy D_physical,c. Apply MIF10
to that constant unit row. The limiting outgoing unit-row response is
minus h^sigma times the spatial stable Dirichlet energy, so

             D_physical,c -> h^sigma D_Y.           (MIF12)

This argument proves the energy limit without an unproved interchange
of posterior derivatives. For a nontrivial bounded two-position binary
prior at a fixed h, b_Y is nonconstant and D_Y>0. Hence the physical
vertical dissipation can remain strictly positive despite MIF11.

For an actual immutable spatial tag with the inherited fixed-cutoff
Dini outgoing risk, MIF6 supplies the same Dini upper bound uniformly
in c. The binary coefficient covariance is at most C b_c(1-b_c), and
the relative second physical-velocity score of g_h^c is inherited by
convolution from the free copy. Thus the centered covariance error is
bounded by C r_c/h, as in BDC. These facts may be combined with the
exact MIF4 faces to pay finite or microscopic currents; they do not
force the outgoing covariance to vanish at a fixed macroscopic h.

## MIF6. Provenance checked and the exact remaining obstruction

Targeted repository searches did not locate an earlier note with exactly
the initial-macrovelocity free semigroup MIF1--3. That is a record of the
search, not a claim of exhaustive novelty. The following close antecedents
were inspected and constrain its interpretation:

- SFC, `../../standard_unrevealed_future_copy_balance_20261027a.md`, for
  the actual free-copy perspective identity and all its true faces.
- SSD, `../2026-10-28-continuation/row_shear_smoother_design_probe.md`,
  `eea7618e121d8115251d4c22efc9f1f97d2ece6d`, especially its zero-full-
  trace hypothesis and its separate macrovelocity triangular example.
- BVE, `../../broad_velocity_entropy_20261025.md`,
  `52a8dacef07964e6cc3842f35a60d5e8481bf3bd`, sections 1--3: broad
  observation alone leaves projected compression, and the correlated
  Gaussian apparent positive term cancels in outgoing coordinates.
- OCP, `copy_outgoing_projection_and_amplitude_debit.md`,
  `09b16b9a781399b531063b2a94ce28d4ff30ed41`, for the exact natural
  outgoing residual current; BDC/SCL/LDB/LDN as reconciled in FCT7.

The useful exact result is the positive semigroup with the genuine
nonidentity initial face, together with its full-response broad limit.
The broad limit is the already identified natural outgoing problem.
The hidden-row coefficient covariance in that problem remains. No
smallness of it, favorable total sign, or spatial communication estimate
is supplied by sending c to infinity.

## MIF7. A complete stable outgoing response can be positive at any strict contrast

The lack of a pointwise sign can be made explicit for the surviving
outgoing response, including its negative square. This is a FROZEN
initial-law calibration, not a sharp zero-loss kinetic family.

Use d=1 and sigma=1, normalizing the Cauchy generator by
nu_0(dw)=pi^(-1)|w|^(-2)dw so its symbol is -|xi|. At a fixed horizon
h_*>0 whose natural outgoing noise has amplitude one, put mass 1/2 at
(X,V,I)=(0,0,1), and masses 1/4 each at (ell,0,0) and (-ell,0,0).
Here ell>0 is a small spatial separation. The binary tag is a
deterministic spatial function on three distinct physical states. Let the physical row be k_1 nu_0 at the
central state and k_0 nu_0 at the two outer states, with k_0>k_1>0.
A smooth bounded scalar coefficient taking those values may be used.

Write kappa_a(y)=a/[pi(a^2+y^2)], kappa=kappa_1, and let

    f_1(y)=kappa(y),
    f_0(y)=[kappa(y-ell)+kappa(y+ell)]/2,
    b(y)=f_1(y)/(f_0(y)+f_1(y)).

The full outgoing information is E=(1/2)integral f_1^2/(f_0+f_1).
For scalar departure rates j_0,j_1, the ENTIRE physical response is

    T_out=(h_*/2) integral
        [2b j_1 partial_a f_1
                    -b^2(j_0 partial_a f_0+j_1 partial_a f_1)]dy,   (MIF13)

where both amplitude derivatives are evaluated at a=1 in the two
displayed Cauchy convolutions. The factor h_* comes from the actual
spatial displacement h_*w. This expression is the full perspective
derivative, not merely a covariance cross term.

The even small-ell expansion f_0=kappa+(ell^2/2)kappa''+O(ell^4) gives

    T_out=h_*(j_0-j_1)ell^2/16
          integral kappa''(partial_a kappa)/kappa
                               +O(h_*(j_0+j_1)ell^4).          (MIF14)

The integral of partial_a kappa'' is zero, and all ell^0 terms integrate
to zero. At a=1 the remaining integral is exactly

    (1/pi) integral (6y^4-8y^2+2)/(1+y^2)^4 dy=1/2.

For example the three integrals with numerators 1,y^2,y^4 are
5pi/16, pi/16, pi/16, respectively. Hence

    T_out=h_*(j_0-j_1)ell^2/32
                               +O(h_*(j_0+j_1)ell^4).          (MIF15)

The remainder is rigorous uniformly for small ell: Cauchy spatial and
amplitude derivatives of each required finite order are bounded by a
constant times kappa on this fixed amplitude interval, shifted kernels
are uniformly comparable to kappa, and the denominator f_0+f_1 is
bounded below by kappa. Taylor remainders of the rational perspective
integrand are therefore dominated by C kappa. Integration is justified
without a moment assumption.

Take j_i=k_i for the full physical row, or j_i=k_i-A for the residual
row with any 0<A<=k_1/2. In both cases j_0-j_1=k_0-k_1>0, so MIF15
is strictly positive for sufficiently small ell>0, at ANY fixed strict
contrast. A horizon with unit natural amplitude exists: h_*=(2/A)^(1/2).
Other fixed amplitudes are equivalent by spatial scaling. By MIF10 the
full macro-initial copy has this same positive response in its broad-c
limit, and hence also for sufficiently large finite c.

This example does not persist as an immutable spatial partition under
its actual future evolution and supplies no original U_alpha with small
source. It cannot refute a time-integrated sign estimate using those
additional structures. It only rules out deducing a universal pointwise
nonpositive full residual current from broad initial noise, spatial
readability at one time, or stable ellipticity alone.

Related inherited obstructions were checked: `../../covariance_obstruction.md`,
`0c569601840f912d2cd0bd2ea64f587798873681`, gives a positive covariance
error at zero instantaneous original label dissipation; and
`../../positive_current_insertion_power_obstruction_20261027a.md`,
`d189e93d21461f26ee411571a3111332b990d4ec`, retains the complete negative
square for a positive finite Gaussian-current example. MIF13--15 are a
short complete stable-row calibration for this note's outgoing limit.

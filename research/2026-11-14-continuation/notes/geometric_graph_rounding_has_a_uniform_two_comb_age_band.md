# Geometric graph rounding has a uniform two-comb age band

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **GLB**, version 1.
Status: positive exact local lemma for the proposed frozen graph construction.
Independent audit requested. No actual kinetic-law assertion is made.

The relative comb phases need not be controlled through all old-parent
switches. Divide the age band into short blocks, remove a small set of
outputs near moving old-parent boundaries, and keep each parent pair
fixed on the remaining outputs. The phase then sweeps at speed comparable
to the inverse natural velocity scale. A global L1 comparison pays every
discarded output region and the complete stable tails before any positive
local circle gap is used.

## 1. Exact one-step hypotheses

Work on the unit spatial circle, using degree-one lifts for output maps.
Fix 0<sigma<2, 0<kappa_0<kappa_1, and

    beta=1+1/sigma,
    h_n=r h_prev,       delta_n=h_n^beta,
    delta_prev=h_prev^beta,
    rho_n=delta_n/h_n=h_n^(1/sigma).                 (GLB1)

Assume 0<r<=1/4 and that delta_n^(-1) is an integer. Let v_i(x),
i=0,1, be one-periodic piecewise affine functions with finitely many
parents per period, satisfying:

- On each parent interval, v_i(x)=-x/h_prev+C_i/h_prev,
  with that parent's lifted constant C_i.
- Every jump is nonnegative; periodicity and the displayed slope
  therefore give total jump variation 1/h_prev per period.
- The number of parents is at most C_par/delta_prev.
- Uniformly, |v_0|<=eta_v and |v_1-1|<=eta_v, where eta_v<=1/8.

Here C_par is fixed independently of n. Choose the nearest-grid rounding

    Q_(delta,theta)(z)=delta [floor(z/delta-theta+1/2)+theta],
    theta_0=0,       theta_1=1/2,

and define the current rounded velocity

    w_i(x)=[Q_(delta_n,theta_i)(x+h_n v_i(x))-x]/h_n. (GLB2)

The rounding convention at ties is immaterial. Because delta_n^(-1)
is an integer, w_i is periodic. The pre-round map is increasing with
positive jumps and slope 1-r on every old parent.

Take a FIXED band 0<epsilon_0<epsilon_1<1/20 and let

    h=(1-epsilon)h_n,
    epsilon in E=[epsilon_0,epsilon_1].              (GLB3)

Let X be uniform on the circle, I be an independent fair bit, and use
the frozen graph prior (X,w_I(X),I). At the two amplitudes observe

    Y_kappa=X+h w_I(X)+S_(kappa h^(sigma+1)) mod1,

with the full isotropic one-dimensional sigma-stable noise. Denote its
quadratic bit potential by V_n(epsilon,kappa).

There are c_band>0, r_*>0, and rho_*>0 depending only on the displayed
fixed parameters such that, if r<=r_* and rho_n<=rho_*,

    int_E [V_n(epsilon,kappa_0)-V_n(epsilon,kappa_1)]d epsilon
                                              >=c_band. (GLB4)

In particular its dh/h integral on the same age band has a positive
structural lower bound. This is a full posterior-potential statement,
including its complete denominator and all outputs. It is not a lower
bound obtained by dropping a signed density integrand.

## 2. The two local combs and their exact common normalization

Write

    D_0=1-r,       D_epsilon=1-r+r epsilon,
    ell=delta_n D_epsilon/D_0.                      (GLB5)

On an old parent with constant C_i, the pre-round focal coordinate is
D_0 x+r C_i. A complete current grid cell therefore has input length
delta_n/D_0 and input center

    x_k=[delta_n(k+theta_i)-r C_i]/D_0.

Under the actual current observation map, that cell becomes a tooth of
width epsilon delta_n/D_0, with center

    ell(k+theta_i)-epsilon r C_i/D_0.                (GLB6)

Its density from uniform X is exactly 1/epsilon. The common mean density
over a period is 1/D_epsilon, for BOTH colors. Define the local normalized
phase

    s_i=theta_i-epsilon r C_i/(delta_n D_epsilon),
    phi=s_1-s_0 mod1.                               (GLB7)

Let u_d be the unit-mass uniform tooth on a centered circle interval of
width d=epsilon/D_epsilon. After full stable convolution, the normalized
periodic density is

    q_kappa=u_d * Pi_(a_kappa),
    a_kappa=kappa(1-epsilon)^(sigma+1)(D_0/D_epsilon)^sigma.
                                                            (GLB8)

Here Pi is the period-one stable kernel; its Fourier coefficient is
exp(-a|2pi k|^sigma). The physical local densities are
D_epsilon^(-1)q_kappa(f/ell-s_i).

For these two unit-mass circle densities, define the exact fair-bit
circle potential and gap

    C_kappa(phi)=1/2 int_0^1 q_kappa(y-phi)^2
                           /[q_kappa(y)+q_kappa(y-phi)]dy,
    G(epsilon,r,phi)=C_(kappa_0)(phi)-C_(kappa_1)(phi). (GLB9)

Stable data processing gives G>=0 at every phase. There is a fixed
c_circle>0 such that

    G(epsilon,r,phi)>=c_circle
       when phi mod1 in [1/3,2/3], epsilon in E, 0<r<=1/4. (GLB10)

For completeness, the extra stable convolution has a uniformly positive
uniform component because a_(kappa_1)-a_(kappa_0) ranges in a compact
positive interval. Its contribution contracts the centered posterior
variance by a fixed factor. The fine variance is uniformly positive:
the first Fourier coefficient of q_(kappa_0) is
sinc(pi d)exp(-a_(kappa_0)|2pi|^sigma), bounded away from zero on this
parameter range, and the phase difference on [1/3,2/3] has nonzero first
Fourier difference. The densities also have a fixed finite upper bound.
These facts give GLB10 directly. The common mean factor 1/D_epsilon is
retained when returning to the physical densities.

## 3. Global density comparison, including every discarded sign

The old unrounded output map at age h is

    A_i(x)=x+h v_i(x)=D_epsilon x+(h/h_prev)C_i

on each old parent. It is a monotone degree-one lift with slope
D_epsilon and positive jumps. Its parent-image intervals are disjoint
on the circle and have total length D_epsilon. Their omitted gaps
therefore have total length 1-D_epsilon<=r.

Let Omega_epsilon be the common part of the two colors' parent-image
unions. It is a union of at most C/delta_prev intervals, and

    |circle minus Omega_epsilon|<=2r.                (GLB11)

On each common overlap interval J the two old parent constants are fixed.
Define two comparison densities, at EACH amplitude, by their local
periodic formula GLB8 on J and by zero outside Omega_epsilon. No color
posterior is refitted separately from the full sum of these two densities.

The actual current pushforward has density at most 1/epsilon_0: its map
has positive slope epsilon and nonnegative jumps. On an old image interval
away from C delta_n endpoint strips, it agrees with the corresponding
unblurred periodic tooth pattern. Rounding changes the old output by at
most delta_n/2, so this endpoint statement includes truncated first and
last grid cells.

For any R>=2, remove endpoint strips of width C R delta_n from the common
overlap intervals. Their total length is at most
C R delta_n/delta_prev. On the remaining outputs the two unblurred
patterns agree throughout the stable convolution's local range.
The stable tail beyond R delta_n has probability at most C R^(-sigma),
uniformly in epsilon and the two amplitudes. Both the true unblurred
density and each extended periodic density are bounded by 1/epsilon_0,
so the convolution discrepancy on this bulk is at most C R^(-sigma)
after integration. On the omitted gap and endpoint sets, the same density
bound pays their FULL absolute contributions. Therefore, for each color
and amplitude, the GLOBAL L1 difference satisfies

    ||p_(i,kappa)-p_tilde_(i,kappa)||_1
        <=C [r+R delta_n/delta_prev+R^(-sigma)].       (GLB12)

All constants here may depend on epsilon_0, C_par, and the fixed stable
parameters, but not on n. The true convolution's global upper bound is
valid also on gaps. Thus no sign assumption about a potential difference
outside a retained interval is used.

The bounded quadratic perspective is L1-Lipschitz in the TWO color
densities, including subprobability comparison densities. Applying it
globally at both amplitudes pays every omitted output in GLB12. On a
common overlap interval J, averaging the periodic potential over its
complete periods leaves an endpoint error at most C ell. Summing all
endpoints gives C delta_n/delta_prev. Consequently the exact full gap
has the lower bound

    V_n(epsilon,kappa_0)-V_n(epsilon,kappa_1)
       >=int_(Omega_epsilon) G(epsilon,r,phi(f,epsilon))
                                      df/D_epsilon
            -C [r+R r^beta+R^(-sigma)].               (GLB13)

The phase is constant on each overlap interval. The full denominator
inside each complete-period integral is exactly q_0+q_1 from GLB9.
The complement was paid in absolute L1 BEFORE the nonnegative circle
gap was used. This is the required normalization and discarded-sign repair.

## 4. Short age blocks keep the parent pair fixed

Partition E, except for one terminal remainder, into blocks J_b of length

    |J_b|=K rho_n,                                   (GLB14)

where K is a structural constant chosen below. At the midpoint of a
block, discard outputs outside Omega and outputs within C K delta_n
of either color's old parent-image endpoints. Every endpoint has
epsilon-speed at most

    h_n sup_i ||v_i||_infinity<=C h_n.

It therefore moves at most C K delta_n over the block. On all retained
outputs f, the SAME old parent pair persists throughout J_b. The
discarded output length is at most

    2r+C K delta_n/delta_prev=2r+C K r^beta.           (GLB15)

This argument is on the circle with lifted parent constants. Passing
through the period seam changes both lifts consistently and does not
change the relative phase. It does not require estimating the accumulated
phase jumps when a parent changes, because those outputs were excluded
on this block with the displayed cost.

For a retained f, let x_i solve A_i(x_i)=f using the consistent lifts.
Then

    C_i=x_i+h_prev v_i(x_i)
       =f+(h_prev-h)v_i(x_i)
       =f+h_prev D_epsilon v_i(x_i).

In particular

    C_1-C_0=h_prev D_epsilon[v_1(x_1)-v_0(x_0)],
    1-2eta_v<=v_1(x_1)-v_0(x_0)<=1+2eta_v.           (GLB16)

The constants C_i are fixed on the entire block. Differentiate the
UNWRAPPED relative phase from GLB7 at fixed f:

    partial_epsilon phi
       =-r D_0(C_1-C_0)/(delta_n D_epsilon^2)
       =-[D_0/D_epsilon]
             [v_1(x_1)-v_0(x_0)]/rho_n.              (GLB17)

Thus its absolute speed lies between c/rho_n and C/rho_n, and its sign
is fixed. Choose K large enough that every block sweeps at least four
whole unit phase periods. The inverse derivative bounds then show
that the subset with phi mod1 in [1/3,2/3] has length at least
c_phase |J_b|, independently of its initial phase and of f.

Fubini over the retained outputs and all complete blocks gives

    int_E |{f in Omega_epsilon: phi(f,epsilon) in [1/3,2/3]}|
                                                           d epsilon
      >=c_phase [1-2r-C K r^beta][|E|-K rho_n].       (GLB18)

No local-to-global assertion about a discontinuous phase is made here.
The estimate is obtained on actual blocks where both old parents remain
fixed, with all excluded sets quantitatively retained.

## 5. Parameter order and the positive band gap

The circle lower bound c_circle and the phase speed constants are
uniform for 0<r<=1/4. First choose K for GLB18. Next choose R large
enough that the full stable-tail term in GLB13 is much smaller than
c_circle c_phase. Then choose r small enough that

    r+R r^beta+K r^beta

has the same property. Finally choose rho_n small enough that
K rho_n<=|E|/2. Integrate GLB13, use GLB10 and GLB18, and absorb
the displayed absolute errors. This proves GLB4 with a fixed positive
c_band. Each choice is independent of n and of a lower age cutoff.

Since dh/h=d epsilon/(1-epsilon) up to orientation, nonnegativity of
the exact global amplitude gap and the bounded factor 1/(1-epsilon)
give a positive logarithmic-age contribution from the same band.

If a subsequent construction replaces w_i by a limit W_i with

    sup_x |W_i-w_i|<=C rho_n r^(1/sigma),

the output shifts by at most C delta_n r^(1/sigma) on this band.
The stable kernel's full L1 translation estimate pays a two-color
output error at most C r^(1/sigma), hence the same perspective pays
that amount in the full gap. Choosing r still smaller preserves a
positive band bound. This is only a deterministic comparison; no
changed physical law is introduced.

## 6. Provenance and remaining assembly

/root/covariance_gate proposed the recursive graph rounding and owns
the global compact-prior construction. Root identified the viable side
h=(1-epsilon)h_n, reconstructed its tooth spacing, and explicitly
required a repair for discarded signed output contributions. This
author derived the short-block fixed-parent phase argument and the
global L1 comparison GLB12--13. The full posterior denominator,
old-parent image gaps, and complete stable tails are retained.

The hypotheses here are to be verified for each recursive stage by
the construction note. Summing disjoint geometric age bands and passing
to one fixed limiting prior are separate assembly steps. This lemma
does not by itself assert a native law, the all-scale KLP premise, or
a counterexample to the authoritative kinetic Holder target.

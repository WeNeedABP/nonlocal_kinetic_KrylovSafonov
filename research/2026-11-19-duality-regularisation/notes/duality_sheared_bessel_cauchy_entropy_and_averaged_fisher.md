# Sheared Bessel carriers: logarithmic comparison and an averaged Fisher budget

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary theorem candidate; independent audit requested. This
reopens the explicit Gaussian-tail obstruction in the three-density
ledger with a different positive observer. The moving shear is retained
exactly. Averaging the shear pays a useful weighted auxiliary Fisher
budget, but does not establish its critical zero-weight endpoint or
the physical matrix coercivity required by the target.

Inputs read in full:

- `challenge_sheared_bessel_three_density_ledger.md`, blob
  `47a7da9f7dcf89165252625868829279c1a38a6d`. Its equations T1--T25
  are the three-density setting referenced here.
- `duality_kinetic_cauchy_reverse_carrier_budget.md`, blob
  `4a9168ad1eb25196cc028315b507eab448b079a3` (KC), independently audited
  in `../audits/challenge_audit_kinetic_cauchy_reverse_carrier.md`, blob
  `4078b05850304751302387eb58609d5b50a1f765`.
- Historical GHO, `../../2026-10-30-second-window/flux_gaussian_small_heavy_observation.md`,
  blob `7a6bd2f51cba276795072c1a020949ff80f05ae9`, already constructs a
  Gaussian observation with a small infinitely divisible polynomial
  tail, increasing-observation entropy signs, relative derivative and
  power-collision bounds, and its exact additional current. The general
  use of a Gaussian plus polynomial tail is therefore an antecedent,
  not a novelty claimed by KC or this note. The specific resources below
  are the kinetic reverse-pair entropy and the bounded-shear Fisher
  average with its exact moving term.

## 1. The exact three observed densities

Use KC's common positive observer S_h=G_(Q(h))*K_h, with kinetic
Cauchy exponent `int_0^h s^(a-1)|eta+s xi|ds`, a>=1. Its auxiliary
generator is

    A_h=div(B(h)grad)+h^(a-1)L_h,
    B=Q'/2>=0.                                       (S1)

The Bessel kernel has fixed m>0 and 0<b<1. Write

    J_l f(x,v)=int Psi_m(w)f(x+l w,v-w)dw,
    f_h=S_h*mu, g_h=J_0 f_h, z_(h,l)=J_l f_h.        (S2)

Every J_l is a positive self-adjoint phase convolution. Its observed
noise is (-lW,W). All convolution labels and the original prior are
kept fixed while taking the h derivative at a FIXED l.

For an arbitrary finite prior of mass M, both relative entropies obey

    D(g_h||z_(h,l)), D(z_(h,l)||g_h)
       <=M[C+N log(1+A |l|/h^(a+1))],
    N=2d+2, A=(db/m)^(1/2).                          (S3)

The value at l=0 is exactly zero; the harmless C in this general upper
bound need not be sharp there. In particular for |l|<=K h,

    both entropies <=M[C+N log(1+A K h^(-a))].        (S4)

To prove S3 retain the latent original point, Gaussian noise and
Bessel mark W. The two conditional Cauchy observations differ only
by the spatial translation (-lW,0). In KC's normalized coordinates
its magnitude is |lW|/h^(a+1). KC C7 bounds its translation entropy
in EITHER orientation. Data processing, joint convexity and Jensen
for log give S3. There is no moment assumption on the original prior;
only the known second moment of the independent Bessel mark is used.

Thus the Gaussian point-prior bounds of order h^(-p) in T24--T25 do
not apply to this observation. This statement alone gives no pointwise
ratio bound and no moving-shear dissipation identity.

## 2. The moving derivative and its precise carriers

For fixed l the two densities in S2 have the SAME generator A_h.
For l(h)=kappa h, define

    M_l f(x,v)=int w Psi_m(w)f(x+l w,v-w)dw,
    partial_l J_l f=div_x(M_l f).                    (S5)

The first moment of the Bessel mark is finite, so these are well-defined
after the positive smoothing. The equivalent Stein formula is

    M_l f=-(b/m)(D_v-l D_x)P_l J_l f,
    Phat_l=(1+|eta-l xi|^2/(2m))^(-1).               (S6)

It follows by differentiating the Bessel characteristic function, not
by changing the physical source row.

Let I_B(g||z)=int g|grad log(g/z)|_B^2 and let D_L(g,z) denote KC's
nonnegative common-jump entropy dissipation in that orientation. At
fixed l, the standard common-flow identities are

    partial_h D(g||z)=-I_B(g||z)-h^(a-1)D_(L_h)(g,z),
    partial_h D(z||g)=-I_B(z||g)-h^(a-1)D_(L_h)(z,g). (S7)

Along the actual moving l=kappa h the exact extra terms are

    d_h D(z||g)
       =-I_B(z||g)-jump
          -kappa int M_l f.grad_x log(z/g),          (S8)
    d_h D(g||z)
       =-I_B(g||z)-jump
          +kappa int g (M_l f/z).grad_x log(g/z).    (S9)

For smooth inputs these follow by the ordinary first variation and
integration by parts. The equivalent weak versions retain the same
moving term. It cannot be removed by replacing the fixed-l derivative
in S7 with the total derivative along l=kappa h.

The source of the carrier distinction is explicit:

    M_l f/z=E[W | observed state under z],
    int |M_l f|^2/z<=M db/m.                         (S10)

S10 pays the flux in S8 with the z carrier. It does NOT bound
`int g|M_l f/z|^2`, which occurs in S9. Even the legitimate S8 bound
followed by Young against the natural Gaussian spatial Fisher costs
`C M h^(-p-1)/m` for Q_p or Q_diag. This is merely the cost of that
estimate, not a new sharpness theorem for the Cauchy observer.

For a point prior, the quantity in S10 tends to M db/m as h tends to
zero: the velocity observation is W plus independent noise tending
to zero in probability, so its conditional mean estimates W in L2.
For completeness one can first approximate W by bounded Lipschitz
functions, estimate those by the same functions of the observed
velocity, and then use the finite second moment of W. This argument
does not require a second moment of the Cauchy noise. Thus its
posterior-flux norm is not small merely because the smoothing scale
vanishes; any sharper combined estimate needs additional cancellation.

## 3. Bounded shear averaging removes the derivative from the auxiliary budget

Fix a nonnegative C1 compactly supported function omega on the real
line, with int omega=1 and support in [-K,K]. It may instead be
supported in a prescribed positive interval of useful shears. Put

    F(h,l)=D(g_h||z_(h,l)),
    Fbar(h)=int omega(u)F(h,h u)du,
    Ibar(h)=int omega(u)I_B(g_h||z_(h,h u))du,
    Jbar(h)=int omega(u)h^(a-1)D_(L_h)(g_h,z_(h,h u))du.

For smooth inputs the exact identity is

    Ibar+Jbar=-Fbar'
        -h^(-1)int [omega(u)+u omega'(u)]F(h,h u)du. (S11)

Indeed differentiate at fixed u, use S7 for the fixed-l derivative,
and write `u partial_l F=(u/h)partial_u F` before integrating by
parts. The same statement with a dissipation inequality suffices for
arbitrary finite priors. A particularly direct weak proof tests S7
at fixed l against `h^(theta-1)omega(l/h)` and changes variables
l=hu only after the integration by parts. It does not require a
classical l derivative for the limiting prior.

Let C_omega=int|omega+u omega'| and theta>0. From S4 and S11,

    int_0^H h^theta [Ibar(h)+Jbar(h)]dh
       <=M H^theta(1+C_omega/theta)
          [C+N log(1+A K H^(-a))+Na/theta].          (S12)

To check the endpoint, epsilon^theta Fbar(epsilon) tends to zero by
S4, and the terminal entropy term has the favorable sign. Bound the
remaining kernel-weight term by C_omega and integrate the logarithm
exactly as in KC C12. The same theorem holds with both orientations
reversed; hence either g or z is the DIRECTLY paid carrier in its
corresponding averaged Fisher.

This is a genuine all-prior moving-observation resource: the derivative
of the shear has been paid by the entropy values, not by the wrong
posterior carrier or an h^(-p-1) Young error. Its constants can grow
as theta tends to zero. No theta=0 estimate follows from S12.

## 4. A matching bounded-label auxiliary budget

Let an ORIGINAL passive matrix or vector label A satisfy |A|<=C_A
relative to a positive finite prior nu of mass M. For fixed l define

    n_(h,l)=J_l S_h nu,
    q_(h,l)=J_l S_h(A nu),
    V(h,l)=int |q_(h,l)|^2/n_(h,l)<=C_A^2 M.         (S13)

Both numerator and denominator obey S1 at fixed l. The Pearson
perspective identity therefore pays

    -partial_h V>=2 int n_(h,l)
                  |grad(q_(h,l)/n_(h,l))|_B^2,      (S14)

with an additional nonnegative common-jump dissipation. Applying the
same shear-weight integration by parts gives, for theta>0,

    int_0^H h^theta int omega(u) int n_(h,hu)
                  |grad(q/n)|_B^2 du dh
       <=(C_A^2 M/2)H^theta(1+C_omega/theta).        (S15)

The coefficient label is fixed during the auxiliary derivative. This
applies to a bounded elliptic physical matrix observed relative to
its ACTUAL potential carrier. It does not assert that the coefficient
itself solves a common physical evolution. No physical derivative
of a time-dependent row has been introduced or discarded.

## 5. The surviving physical rectangle

The exact original positive-matrix flux still has carrier g=J_0 f.
For a sheared observed density z=J_l f its flux is J_l(A g), with
carrier J_l g and passive label J_l(A g)/(J_l g). It is not A z.
S12--S15 can be applied to these actual convolved pairs and labels.
In particular common convolution decreases their RELATIVE ENTROPY;
applying the common auxiliary identity anew to J_l f and J_l g at
fixed l, followed by the same shear average, gives the corresponding
Fisher budget with its actual carrier J_l g. No pointwise monotonicity
of relative Fisher under an arbitrary convolution is asserted.
None of these estimates changes the original physical flux.

The physical transport term of J_l is partial_l J_l. Its exact
cancellation against a moving auxiliary derivative is the T11 identity
of the three-density note. With KC's same-sign Cauchy observer, the
direction T-kappa^(-1)partial_h leaves a real Cauchy contribution;
KC C16 pertains instead to T+partial_h. These signs must not be mixed.

The parent is separately examining the adverse SINGLE-DENSITY Cauchy
entropy payment when a>1/sigma. This note neither imports that estimate
for a pair perspective nor treats its moving source as paid by S3.

Finally, a positive power of auxiliary age can make the resources
S12 and S15 finite while also making the fine-face entropy weight
vanish. The critical fine face or a lawful spatial-trace substitute,
the full signed physical collision, and actual original-source tests
remain to be supplied. The logarithmic carrier comparison and averaged
Fisher budget sharpen a specific failed interface; they do not settle
those independent obligations.

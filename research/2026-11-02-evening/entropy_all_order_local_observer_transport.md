# Local observation windows pay un-killed transport for every stable order

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
This uses the original full-row physical population without stopping.
The new localization is in the OBSERVED velocity, not in the physical
velocity or path. The macroscopic signed communication gate is unchanged.

## AOT1. Statement and exact scope

Let d>=1 and 0<sigma<2. Work on [0,T] with the original sharp-family
law P_alpha, its immutable binary label I, bounded initial velocity,
and its actual predictable full increment-even stable-comparable row.
Fix B,c>0 and use the independent product observation

    Y_h=X+N_(B h^sigma),       Z=V+N_c,

where N_a has the isotropic sigma-stable law of amplitude a, and the
two observation noises are independent of the hidden law and each
other. Physical time is included in every conditional expectation.
Put b_h=E[I|Y_h,Z]. Let chi_Q and zeta_L be smooth cutoffs between
zero and one, supported respectively on |y|<=2Q and |z|<=2L, with
Q,L>=1 and ||grad chi_Q||_infinity<=C/Q. They are fixed independently
of alpha and h.

Let T_(tr,chi zeta)^I(t,h) be the frozen passive physical-TRANSPORT
first variation of

    integral chi_Q(y) zeta_L(z) p_h(y,z)b_h(y,z)^2 dy dz.

The physical velocity row is not part of this particular response.
Its other information currents and its genuine time faces are retained
in the full identity, when that identity is used. No row is modified
in this note.

Set

    q_*=d+1+2sigma>2,
    a_*=(q_*-2)/(2q_*)>0,
    b_*=1-1/q_*=a_*+1/2,
    ell(s)=log(e+s)/log log(e^e+s).

For every fixed p>0, every S>=S_0, and sufficiently small alpha such
that p log(1/alpha)>=S,

    integral_0^T integral_(alpha^p)^(exp(-S))
                    |T_(tr,chi zeta)^I(t,h)| dh dt
       <=C_(Q,L) S^(-a_*)ell(S)^(b_*)+C_(Q,L)exp(-S). (AOT1)

For the ONE fixed residual law Q_alpha from FCT, the same inequality
holds with ell(S)^(b_*) omitted. Constants depend on d,sigma,Lambda,
T, the initial velocity bound, B,c and the displayed fixed cutoffs.
They are independent of alpha and the microscopic-window exponent p;
only the eventual small-alpha threshold may depend on p. Empty
integration intervals are interpreted as zero.

This is local in both observation variables and global in the hidden
physical population. Neither a physical velocity exit nor a deletion
of high-velocity paths is used. No claim uniform as L tends to infinity
is made.

## AOT2. An observed velocity window improves the hidden local tail

Define

    a_L(v)=E zeta_L(v+N_c).

The standard isotropic stable density estimate

    p_c(u)<=C_(d,sigma)c/(c^(1/sigma)+|u|)^(d+sigma)

gives, for |v|>=4L+2c^(1/sigma),

    a_L(v)<=C_(d,sigma)c L^d |v|^(-d-sigma).        (AOT2)

Everywhere, 0<=a_L<=1. In particular

    sup_v |v|a_L(v)<=C_(d,sigma,c,L)<infinity,       (AOT3)

because d+sigma>1. One explicit sufficient bound is a structural
multiple of

    R_0+c L^d R_0^(1-d-sigma),
    R_0=1+4L+2c^(1/sigma).

For a fixed h, on physical time times the hidden/noise probability
space use the positive finite measure

    dnu_h=chi_Q(Y_h)zeta_L(Z) dt dP_alpha dP_noise.

The time-collapsed streaming tail VCW11, followed by its fixed
independent-spatial-noise convolution consequence, gives

    integral_0^T E[chi_Q(Y_h)1_(|V|>R)]dt
                              <=C_Q R^(-1-sigma)  (R>=R_1),

where R_1 depends only on the initial velocity bound and structural
constants. Conditional on the hidden (X,V), the spatial and velocity
noises are independent. Thus, for R at least max(R_0,R_1),

    nu_h{|V|>R}
      =integral_0^T E[chi_Q(Y_h)1_(|V|>R)a_L(V)]dt
      <=C c L^d R^(-d-sigma)
             integral_0^T E[chi_Q(Y_h)1_(|V|>R)]dt
      <=C_(Q,L) R^(-q_*).                         (AOT4)

Enlarging C_(Q,L) using nu_h(total)<=T extends this to all R>=1.
This is only a TIME-INTEGRATED hidden-velocity tail. The argument
does not condition the physical dynamics on a future observation,
and it does not assert an arbitrary time-dependent-set density. The
observed Z itself still has its stable tail; that tail has not been
mistaken for a q_*-moment of Z.

For every measurable 0<=F<=4 and m=integral F dnu_h, the weak tail
AOT4 and q_*>2 imply

    integral |V|^2 F dnu_h<=C_(Q,L)m^(1-2/q_*).    (AOT5)

Indeed split at H>=1 and use

    integral |V|^2F dnu_h
      <=H^2m+4 integral_(|V|>H)|V|^2dnu_h
      <=H^2m+C_(Q,L)H^(2-q_*).

Choose H proportional to m^(-1/q_*), treating the bounded-m range
by H=1. This does not assert a strong critical q_*-moment.

## AOT3. The exact channel debit and half-noise subtraction

At each physical time split N_(B h^sigma) into two independent noises
of amplitude B h^sigma/2. Write

    Y_f=X+N_(B h^sigma/2),
    A=E[I|Y_f,Z],
    Y_h=Y_f+N'_(B h^sigma/2),
    r(t,h)=E(I-b_h)^2,
    e(t,h)=E(A-b_h)^2.

The fine and coarse channels have the SAME hidden law and the SAME
observed Z. Therefore, with l=(log 2)/sigma,

    e(t,h)=r(t,h)-r(t,2^(-1/sigma)h)>=0,
    rbar(s)=integral_0^T r(t,exp(-s))dt,
    ebar(s)=rbar(s)-rbar(s+l),
    integral_A^D ebar(s)ds<=l rbar(A)  (D>A).     (AOT6)

The debit in AOT6 is GLOBAL. No monotonicity of a cutoff risk is used.
MCT on P_alpha and FCT on its one fixed Q_alpha give, for the fixed
product reference above and S_0<=s<=1/alpha up to a fixed structural
endpoint adjustment,

    rbar(s)<=C ell(s)/s      on P_alpha,
    rbar(s)<=C/s             on Q_alpha.           (AOT7)

Move the frozen physical transport onto the SECOND spatial noise.
The resulting conditional score is

    S_tr=-V dot grad p_(B h^sigma/2)(N')
                             /p_(B h^sigma/2)(N'),
    |S_tr|<=C_B |V|/h.

Subtract the fine perspective with the fine spatial cutoff. Its score
average is zero conditional on the hidden state, Z and the first noise.
The exact identity is

    T_(tr,chi zeta)^I
      =E chi_Q(Y_h)zeta_L(Z)S_tr(b_h-A)(2I-b_h-A)
       +E[chi_Q(Y_h)-chi_Q(Y_f)]zeta_L(Z)
                                  S_tr(2IA-A^2). (AOT8)

The observed velocity cutoff is already measurable in the fine
channel. Physical spatial transport differentiates neither Z nor
zeta_L, so there is no suppressed velocity-cutoff derivative here.
Such a derivative or a jump-cutoff difference can appear in OTHER
currents of a full dynamic identity; AOT8 makes no assertion about
their sign or payment.

For the second term in AOT8, integrate its signed score FIRST in N'.
Up to the score sign convention, it becomes

    E zeta_L(Z)(2IA-A^2)
                V dot grad(P_(B h^sigma/2)chi_Q)(Y_f).

Since |2IA-A^2|<=1 and the semigroup contracts the Lipschitz norm,
AOT3 gives the pointwise-in-time bound

    |second term|<=C Q^(-1) E[|V|zeta_L(V+N_c)]
                  <=C_(Q,L).                     (AOT9)

No global first physical-velocity moment is used. This is the precise
cutoff repair at sigma<=1.

For the first term, conditional on (Y_f,Z,N') the residual I-A has
mean zero. The weight chi_Q(Y_h)zeta_L(Z) is measurable for that
conditioning. Expanding the two residuals gives the exact identity

    E chi_Q(Y_h)zeta_L(Z)(2I-b_h-A)^2
      =4 E chi_Q(Y_h)zeta_L(Z)(I-b_h)^2
         -3 E chi_Q(Y_h)zeta_L(Z)(A-b_h)^2.        (AOT10)

Its time integral is at most 4 rbar(s). Apply Cauchy--Schwarz in time
and probability to the first term of AOT8, placing the hidden |V|
on the SECOND residual factor. The first squared factor is at most
ebar(s). Apply AOT5 to the second, with F=(2I-b_h-A)^2<=4 and use
AOT10. Consequently

    integral_0^T |T_(tr,chi zeta)^I(t,h)|dt
      <=C_(Q,L)h^(-1)rbar(s)^(a_*)ebar(s)^(1/2)
                                       +C_(Q,L). (AOT11)

All expressions are integrable: the observed-velocity likelihood
already makes the first-moment score locally finite at each time by
AOT3, and AOT4--5 supply the additional integrated squared estimate.
One can first truncate the hidden score and then pass by these bounds;
there is no use of a nonexistent unconditional first or second moment.

## AOT4. Logarithmic blocks and the microscopic conclusion

For a block [A,2A] or a truncation thereof, the monotonicity of rbar
and AOT6 imply

    integral rbar(s)^(a_*)ebar(s)^(1/2)ds
      <=A^(1/2)rbar(A)^(a_*)[l rbar(A)]^(1/2)
      <=C A^(-a_*)ell(A)^(b_*)                  (AOT12)

on P_alpha, with the ell factor absent on Q_alpha. Sum blocks
[2^jS,2^(j+1)S] up to p log(1/alpha). For sufficiently small alpha
they lie in the sharp window of AOT7. The geometric factor 2^(-ja_*)
absorbs ell(2^jS)^(b_*)<=C(1+j)^(b_*)ell(S)^(b_*).
Since dh/h=-ds, the first term of AOT11 gives the first term of AOT1.
The cutoff term AOT9 integrates to C_(Q,L)exp(-S). This proves AOT1.

## AOT5. What is paid and what remains

AOT1 extends ULT's un-killed transport interface to ALL 0<sigma<2,
at the cost of a fixed OBSERVED velocity window. It uses the actual
original label directly, its already paid MCT source trace, the one
genuine product-channel debit, and the actual VCW streaming tail.
There is no fresh passive label, no J-to-I comparison, no future
conditioning of a row, and no alpha/h remainder in this argument.

The constants depend on L. Removing the observed velocity cutoff for
sigma<=1 remains a separate obligation; the raw local hidden tail has
only exponent 1+sigma<=2. The present estimate does not make that
unlocalized moment finite. AOT1 is a compact-observation transport
statement, which may be inserted only in identities retaining every
other compact-observation cutoff term and physical face.

Neither local absolute microscopic control nor a finite full limiting
current determines the sign of the macroscopic mixed current in ARE.
The exact unrestricted Holder target remains unresolved.

## Provenance

- VCW: `root_weak_critical_streaming_velocity_tail.md`, VCW1--6,
  initial frozen blob `48f1e0c66104535c1d66842ac168ef7e06710c8b`.
- ULT: `entropy_unkilled_local_transport_from_critical_tail.md`,
  blob `103722b652dda4f0341bdd6c8e1dfa28f1956588`; its independently
  audited half-noise weighted identity is reused with zeta_L in the
  already observed fine variable. ULT needs sigma>1 without zeta_L.
- MCT: `copy_full_phase_macro_noise_original_profile_trace.md`,
  blob `de6187d2933f0c5ab344f1c381c3dee87f99bb35`.
- FCT: `copy_fixed_channel_macro_observer_trace.md`,
  blob `5fc889c0851bc750b17e172711875405fe6205e5`.

The stable density and its bounded logarithmic derivative are the same
standard reference-kernel facts checked in ISR and BVC. They are used
only for independent observation noises, never for an arbitrary
actual-row transition density.

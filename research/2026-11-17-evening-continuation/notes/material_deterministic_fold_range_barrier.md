# A deterministic positive barrier for the raw native fold

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **DFB28**, version 2.
Status: complete auxiliary barrier construction; independent audit requested.
The unrestricted target and the shifted nonlinear current remain open.

The raw CPB fold can be made strictly positive by a deterministic phase
field whose native transport and COMPLETE stable generator are O(alpha).
A deterministic decreasing time correction makes its combined native
drift nonpositive, so no O(alpha) source is added to the folded inequality.
This avoids assigning a future overshoot to a current-time field. The
classical cutoff correction is explicit, including its true receiving
values. No sign for the resulting Gaussian receiver commutator is claimed.

## 1. Exact inherited hypotheses and fixed-strip scope

Fix H<infinity and beta in (0,min(1,sigma)). The ancient sharp field U_alpha
and the CPB classical fields W_j satisfy the following inherited facts,
with alpha<=beta/8:

* On the fixed strip [0,H], the two-anchor AHB range estimate gives

      dist(U_alpha(t,x,v),[0,1])
        <=C alpha (1+log R_H(x,v)) R_H(x,v)^alpha,        (DFB1)

  where R_H>=2 and

      R_H(x,v)<=C_H[1+|v|+|x|^(1/(1+sigma))].

  The latter follows from AHB3's spacetime gauge formula with fixed time,
  before inserting any sample path. All constants below may depend on H.
* W_j approximates U_alpha within delta_j on the entire phase box with
  |x|,|v|<=2R_j, with delta_j->0 and R_j->infinity. Globally
  |W_j|<=M_j<=C_H(1+R_j)^alpha, and M_j may be enlarged to be at least 1.
* On the smaller open box |x|,|v|<R_j there is an original comparison
  row k_j in [lambda,Lambda] with |T W_j+L_(k_j)W_j|<=h_j, h_j->0.
  The actual common CPB row is

      q_j=(Lambda+lambda)/2
          -(Lambda/2) psi(delta_w^2 H_j/[epsilon(t)r(w)]),
      H_j=min(W_j,1-W_j),
      lambda/2<=q_j<=Lambda+lambda/2,                   (DFB2)

  with r(w)=min(|w|^2,1) and epsilon(t)=alpha^2/(1+t)^2.

T=partial_t+v dot grad_x and L_q=(1/2)int delta_w^2 q nu,
nu(dw)=|w|^(-d-sigma)dw. The actual row and all its future marks stay
unchanged. The first exit tau_j includes the true velocity overshoot.

The common law starts from the fixed compact initial tagged distribution.
The upper-row moment estimate gives

    E sup_(t<=H)[|V_t|^beta+|X_t|^beta]<=C_H.            (DFB3)

The position moment follows from X'=V and the fixed finite horizon.

For the raw field, CPB11--12 also give

    sup_(t<=H)E|clip(W_j(t,Z_t))-I|<=C_H alpha+o_j(1),  (DFB4)

where j tends to infinity at FIXED alpha. This includes continued exits.

## 2. The smooth ancient barrier

Put p_kin=1+sigma and choose a fixed C_H'>=1 sufficiently large that

    Q(x,v)=C_H'[1+|v|^2+(1+|x|^2)^(1/p_kin)]

dominates R_H(x,v)^2. For a sufficiently large structural C_b define

    B_alpha(x,v)=C_b[Q(x,v)^alpha-1]+C_b alpha.          (DFB5)

Then, after increasing C_b if needed,

    B_alpha>=dist(U_alpha,[0,1])+alpha.                 (DFB6)

Indeed for R>=2 and y=alpha log R,

    alpha(1+log R)R^alpha
      =alpha e^y+y e^y
      <=C[alpha+e^(2y)-1],

uniformly in the allowed alpha. This deliberately uses twice the range
exponent; DFB1 alone does not justify dropping its logarithm while keeping
exactly the original exponent.

The barrier has the pointwise estimates

    |T B_alpha|+int|delta_w^2 B_alpha|nu(dw)<=C_H alpha. (DFB7)

Here T B_alpha=v dot grad_x B_alpha, since this fixed-strip barrier is
time independent. Both estimates are global in phase, with every stable
mark retained.

### Transport estimate

Write A(x)=1+(1+|x|^2)^(1/p_kin), so Q=C_H'(A+|v|^2).
For alpha<1/2,

    sup_v |v|(A+|v|^2)^(alpha-1)<=C A^(alpha-1/2).

Also

    |grad_x A|<=(2/p_kin)|x|(1+|x|^2)^(1/p_kin-1).

Their product is bounded by a constant times
(1+|x|^2)^((alpha-sigma/2)/p_kin), hence by a constant when
alpha<=sigma/2. The prefactor alpha in differentiating Q^alpha proves
the transport part of DFB7.

### Full stable second-difference estimate

For fixed x,v let R=(A+|v|^2)^(1/2)>=1. On |w|<=R/2 the Hessian bound

    |D_v^2 (A+|v|^2)^alpha|<=C alpha R^(2alpha-2)

holds throughout the relevant segment, so this part of the integral is
at most C alpha R^(2alpha-sigma). For the complement rescale w=R y,
v=R e, A=R^2 a, where a+|e|^2=1. It suffices to bound, uniformly in
0<a<=1 and |e|<=1,

    int_(|y|>1/2) |(a+|e+y|^2)^alpha-1|
                       |y|^(-d-sigma)dy<=C alpha.      (DFB8)

Use |r^alpha-1|<=alpha |log r|max(1,r^alpha). The possible logarithmic
singularity near y=-e is uniformly integrable: its negative part is at
most |log |e+y|^2| on |e+y|<1, and |y|^-d-sigma is bounded on this
tail region. At infinity the integrand is bounded by
C alpha log(2+|y|)(1+|y|)^(2alpha)|y|^(-d-sigma), integrably uniformly
when 2alpha<=sigma/2. Applying the same bound to -y proves the absolute
second-difference estimate C alpha R^(2alpha-sigma)<=C alpha. This is
an estimate of the FULL integral, not only of its signed principal value.

In particular every even q in a fixed bounded stable interval satisfies

    |T B_alpha|+|L_q B_alpha|<=C_H alpha.               (DFB9)

### Moment estimate

Since Q^alpha-1<=alpha(log Q)Q^alpha and alpha<=beta/8, DFB3 gives

    E sup_(t<=H) B_alpha(X_t,V_t)<=C_H alpha,
    E sup_(t<=H) B_alpha(X_t,V_t)^2<=C_H alpha^2.        (DFB10)

The logarithms are absorbed by the beta moment, with a fixed positive
gap between the powers. No high raw-field moment is required.

## 3. A legal correction for the classical cutoff field

Choose a smooth radial chi on R^d with 0<=chi<=1, chi=0 on the unit
ball and chi=1 outside the ball of radius 2. Define

    D_(alpha,j)=C_H alpha+C_cut M_j R_j^(-sigma),
    B_(alpha,j)(t,x,v)=B_alpha+delta_j
         +2M_j[chi(v/R_j)+chi(x/R_j)]
         +D_(alpha,j)(H-t),
    Htilde_j=H_j+B_(alpha,j).                          (DFB11)

The constants C_H and C_cut are chosen to dominate the upper generator
bound for the time-independent terms proved below. They are independent
of j and alpha in the stated range. The added term is nonnegative for
0<=t<=H and is deterministic at the current physical time.

Then Htilde_j>=alpha everywhere on the full phase strip. Inside the
2R_j box, DFB6 and the delta_j approximation prove this. Outside that
box at least one chi equals 1, while H_j>=-M_j; the extra term covers
the full raw receiving value. This is a deterministic Borel field, not
an adapted running maximum or a future-dependent shift.

On the PRE-exit box the cutoff terms have zero transport derivative.
The x cutoff has zero velocity generator there. Scaling the full
stable integral of the smooth bounded velocity cutoff gives

    |T B_(alpha,j)|+|L_(q_j)B_(alpha,j)|
              <=C_H alpha+C M_j R_j^(-sigma),
    (T+L_(q_j))B_(alpha,j)<=0.                         (DFB12)

Indeed the time-independent terms have upper combined drift at most
D_(alpha,j). The new time derivative is exactly -D_(alpha,j), while
the added phase-constant term has zero jump generator. This also pays
the cutoff generator error rather than leaving it as a positive source.

The actual q_j need not be homogeneous; its upper bound suffices for
this absolute estimate. As alpha<sigma, the last term tends to zero.

At ordinary times and at the true stopping time, the cutoff contribution
has expectation at most

    C_H M_j R_j^(-beta)=o_j(1),                        (DFB13)

by the same maximal beta-moment that pays CPB's true exit. Thus

    sup_(t<=H) E B_(alpha,j)(t,Z_t)<=C_H alpha+o_j(1),
    sup_(t<=H) E Htilde_j(t,Z_t)<=C_H alpha+o_j(1).      (DFB14)

For the second inequality, H_j<=min(clip W_j,1-clip W_j)
<=|clip W_j-I|, and use DFB4. The statement also holds at the stopped
path with its actual receiving phase, by the CPB stopped fidelity bound.
The actual cutoff receiving values and their moment errors are retained
until after the fixed-alpha j limit.
The time correction adds at most H D_(alpha,j) to the expectation,
which is O_H(alpha)+o_j(1). Thus it does not change DFB14's scale.

## 4. The exact native one-sided drift

Let A_W=int|delta_w^2 W_j|nu and
R_w=s(W_j)delta_w^2W_j-delta_w^2H_j>=0. CPB's SAME folded row gives

    (T+L_(q_j))H_j
       <=-(lambda/4)A_W-(lambda/4)int R_w nu
                                    +h_j+eta(t),      (DFB15)

in its precise local jump/Tanaka sense; eta=O(alpha^2). Consequently,
before the true exit,

    (T+L_(q_j))Htilde_j
       <=-(lambda/4)A_W-(lambda/4)int R_w nu
                                      +h_j+eta(t).    (DFB16)

No statement of DFB15 is made for an arbitrary alternative row. It is
the specific fold selector in DFB2 that supplies the negative A_W term.
The positive barrier itself has the absolute generator estimate DFB9
under every fixed upper-bounded even row. Its time correction in DFB11
is chosen using that uniform bound, so its nonpositive combined drift
does not require any further special property of the folded row.

The use of a nonsmooth raw fold is inherited exactly from CPB: pair on
finite annuli, retain nonnegative Tanaka losses, and pass by monotone
convergence. The smooth barrier adds an ordinary integrable drift and
does not erase any of those losses.

## 5. What this pays in a power-fold correction

For any positive Gaussian observation of the same parent law, put

    m_H(y)=E[Htilde_j(Z)|Y=y],
    G_H=int P(y)m_H(y)^p dy,          0<p<=1.

Then m_H>=alpha. After the fixed-alpha classical limit, DFB14 and
Jensen give G_H<=C_H^p alpha^p. For a=d^(-p) with
d comparable to alpha log L, L=log(1/alpha),

    a G_H<=C_H^p(log L)^(-p).                          (DFB17)

The remaining positive error eta(t)=O_H(alpha^2) in DFB16, tested
against the power derivative a p m_H^(p-1), costs at most

    C_H a p alpha^(p+1)=C_H p alpha(log L)^(-p).        (DFB18)

The deterministic barrier contributes no positive native source.

For each fixed alpha the errors h_j and delta_j and cutoff moment errors
are first sent to zero. A factor alpha^(p-1) may multiply these vanishing
errors in that order. No uniform-in-j shrinking-alpha exchange is used.

DFB18 is the native tangent source estimate. It does NOT prove that
subtracting a G_H from a variance-power current preserves a useful
Gaussian or physical dissipation. Spatial transport of observation
coefficients, the full shifted receiver commutator, and a positive-part
restriction to the variance-dominated region must still be derived.
The barrier removes a positivity/source obstruction at exactly that
remaining use-point; it does not supply the missing current inequality.

## Provenance and source checks

* AHB: `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`, completely read and checked.
* CPB v2: `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, completely read.
* NFT28 v1: `material_native_fold_tangent_and_live_square_defect.md`,
  blob `21d0251fb54c46e150e9cef8bdd9a4d7a090a67e`, for the fixed-output
  favorable tangent and the explicitly unclosed shifted current.

This note uses repository hypotheses and elementary estimates only.
No external regularity theorem or hidden density is used.

Version provenance: the exact version-1 source is preserved at
`../versions/material_deterministic_fold_range_barrier_v1.md`,
blob `7597a8e7aba8a05a98f00ea3113374b22d27cd9e`. Version 2 incorporates
root's deterministic decreasing-time correction. The range and absolute
generator estimates are unchanged; the combined barrier drift becomes
nonpositive and DFB16--18 now retain only the original h_j+O(alpha^2)
error. The shifted nonlinear current remains unproved.

# Independent audit of the Gaussian density telescope

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/gaussian_density_telescope_unit_spatial_debit.md`.
Frozen source blob: `019c5427fdd1a1abe9b7ee83811b85831abea6ee`.
Verdict: **NO_GAP_FOUND in the stated covariance, entropy, and displayed
absorption-test scope**. This is a written mathematical review, not
formal verification and not an audit of an asserted target theorem.

The source explicitly leaves the retained velocity-Fisher gain open.
I checked the repaired covariance path, fixed-tensor comparison,
physical spatial sign, amplitude/age constant and entropy telescope
independently. I did not treat its final coefficient as a lower bound
for the actual entropy production of every physical law.

## 1. Covariance and physical equation

For `L_t=(-t Id,Id)^T`, one has `partial_t L_t=-E`. At fixed physical
`s`, differentiating

    K=beta L_(s+h)L_(s+h)^T+c h EE^T+theta Sigma_(s,s+h)

gives exactly

    partial_h K
      =(sqrt(theta)L_(s+h)-beta/sqrt(theta)E)
        (sqrt(theta)L_(s+h)-beta/sqrt(theta)E)^T
         +(c-beta^2/theta)EE^T.

Thus `c>beta^2/theta` is sufficient for Loewner monotonicity and
strict positive definiteness at every positive age. Integrating from
zero gives `K>=beta L_sL_s^T`; the stated inverse leverage follows.

At fixed terminal `t`, the beta term is fixed and
`partial_s K=-theta L_sL_s^T-c EE^T`. Consequently the convolved
physical equation has the negative spatial term `-c Delta_y p`.
Its sign is not changed by the Galilean coordinate convention. The
source keeps this term in GDT6 and in its entropy equation.

## 2. Fixed physical tensor and the outer receiving tail

For a physical segment shift `a=L_s vartheta w`, `|w|<=R`, the
leverage bound gives `a^T K^(-1)a<=R^2/beta`. Completing the square
directly in the covariance-`2K` Gaussian gives

    g_K(z-a)^2/g_K(z)
      <=(1+delta)^d exp[(1/2+1/delta)R^2/beta]
                                       g_((1+delta)K)(z).

The determinant factor is `(1+delta)^d` because the phase dimension
is `2d`. Jensen over the fixed positive segment measure, followed by
Holder and contraction under convolution by `g_(delta K)`, yields
the claimed `V<=C E` for `1<r<2`. No density of the original phase law
and no upper pointwise bound for the tensor label `n/p` is used.

For the lower bound, pair the `+a` and `-a` segment shifts. Their
average Gaussian likelihood is at least
`exp[-R^2/(4beta)]`. Radial integration of `w tensor w` over the ball
then gives precisely

    l |S^(d-1)| R^(2-sigma)
             exp[-R^2/(4beta)]/[2d(2-sigma)]

as an admissible lower eigenvalue. The increment-even row is the
premise supporting that paired lower estimate.

For the finite outer collision, the elementary Young inequality used
in the source has the correct orientation:

    r a b^(r-1)<=a^r+(r-1)b^r.

After subtracting `r a^r`, this leaves `(r-1)(b^r-a^r)`. Translation
of the receiving term and the row interval `[l,L]` then gives
`(r-1)(L-l)nu{|w|>R} E`. In particular the factor `r-1` in GDT7 is
valid; it was not obtained by interchanging the source and receiver
rows or by assuming source-receiver symmetry.

## 3. Entropy derivatives and the spatial amplitude

Writing `n=p A`, integration by parts in the physical direction
`D_s` yields the terms

    -r(r-1)int p^r[(A-theta Id):score tensor score
                                  +(D_s A).score].

The strict lower bound on `A-theta Id` permits the stated square
completion. GFT's fixed-label de Bruijn derivative in `theta`, plus
`L_sL_s^T<=4 Sigma_(s,t)/(t-s)`, gives the first term of GDT8 with
a constant bounded for `r` in a sufficiently small fixed interval
above one. The source does not need uniformity as `r` approaches two.

For the spatial amplitude, `partial_c K=(t-s)EE^T`, so

    partial_c E=-r(r-1)(t-s)int p^r|grad_y log p|^2.

This checks the exact contribution `-[c/(t-s)]partial_c E` from
the negative spatial diffusion. Its apparent small factor `r-1`
is already in the amplitude derivative and cannot be inserted again
when telescoping in `c`.

The displayed small-age determinant is also correct: in one coordinate
block, `det K=beta c t+O(t^2)`. The initial entropy therefore grows
at most as `t^(-d(r-1)/2)`, which is integrable for `r` close enough
to one. This initial face does not explain the failure of absorption.

## 4. Sharp amplitude/age dilation

Set `a_*=beta^2/theta`. Integrating the `EE^T` lower part of the
covariance derivative proves

    K_(theta,c1)(s,h)<=K_(theta,c0)(s,C_c h),
    C_c=(c1-a_*)/(c0-a_*).

For necessity at small age, I independently expanded the difference
at `s=0`. Its diagonal entries at leading order are
`(c0 C-c1)h` and `theta(C-1)h`; its mixed entry is
`-beta(C-1)h`. The determinant divided by `h^2` is therefore

    theta(C-1)[(c0-a_*)C-(c1-a_*)].

A smaller `C>1` fails positive semidefiniteness at small age. Thus the
constant used in the source is not an arbitrary oversized comparison
responsible for the limiting factor exceeding one.

The exact age telescope is

    int_epsilon^b [F(h)-F(C_c h)]dh/h
       =int_epsilon^(C_c epsilon)F(h)dh/h
          -int_b^(C_c b)F(h)dh/h.

The later coarse-age term is favorable and was only dropped after
being displayed. On the triangular physical domain, Fubini gives
the fine integral over `s in [0,T-epsilon]` in GDT15. Enlarged copy
ages in the comparison require only the independent Gaussian
observation, not an unprovided future interval of the physical law.

## 5. Entropy comparison and the actual scope of the coefficient

For `p=mu*g_K`, Gaussian log-semiconvexity is
`D^2 log p>=-(2K)^(-1)`. Integration by parts gives

    r int p^r|grad log p|_S^2
       <=(1/2)tr(K^(-1)S)int p^r.

Combined with the covariance entropy derivative, this proves GDT17
with exponent `(r-1)/2`. Increasing `c0` to `c1` is a rank-`d`
positive perturbation, and its determinant ratio is at most
`(c1/c0)^d`. The comparison factor in GDT18 follows.

Since `a_*>0`,

    log[(c1-a_*)/(c0-a_*)]/log(c1/c0)>1.

The limiting spatial coefficient in this particular positive
telescope therefore approaches one from above when `c0/a_*` grows;
it does not become an `O(r-1)` error. The source carefully presents
this as a failure of the displayed absorption argument. It does not
claim that all physical solutions attain the upper comparison, or
that a retained signed velocity-Fisher term cannot produce a strict
margin.

I also checked the optional theta comparison. The lower bound on
`partial_h K` with `c>=4beta^2/theta0` follows from Young's inequality.
In a rescaled one-dimensional block,
`Sigma_(0,12)-3Sigma_(0,1)` has entries `575,-70.5,9` and positive
determinant `204.75`. Hence the stated Gramian comparison holds and
the theta telescope has a fixed `log 12` cost with its separate
`O(r-1)` prefactor. No missing theta-ordering premise is being used
to conceal the spatial term.

## 6. Conclusion and remaining obligation

The frozen source repairs covariance monotonicity, keeps the physical
segments and full receiving tail, and identifies the exact unit-or-
larger spatial debit in its displayed density-entropy telescope.
The claimed scope is supported. It gives no spatial occupation
estimate and no target resolution.

The next actual obligation is a strict estimate using the retained
velocity Fisher term or another signed transport quantity on these
same priors and covariance path. It would be a new mathematical
ingredient, not a consequence of taking `r` closer to one.

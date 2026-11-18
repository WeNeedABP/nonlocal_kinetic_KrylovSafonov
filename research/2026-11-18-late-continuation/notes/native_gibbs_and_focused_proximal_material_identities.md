# Gibbs and terminally focused proximal material identities

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **GPM31**, version 2.
Status: exact identities and a receiving-scope diagnosis; no rough
native-current passage or target closure is claimed.

This accompanies SMF31 v2, blob
`9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`, and GPU31 v2, blob
`080c1f0d5ec3fffe1b4c71dc7f9476ac6eaed0ac`. The time-compatible
quadratic was suggested by `/root`. Its exact material cancellation
is distinct from the fixed diagonal metric calculation below.

## 1. The exact correction for a fixed diagonal Gibbs metric

For clarity use one spatial and one velocity dimension. Let h>=0
be smooth, with growth and derivatives allowing the displayed Gibbs
integrations by parts; polynomial bounds suffice. Fix delta,b,tau>0.
Define the normalized Gaussian reference density

`gamma_(x,c)(y,v)=Z_0^-1
 exp(-[(y-x)^2/(2delta)+b(v-c)^2]/tau)`

and

`U_tau(t,x,c)=-tau log int exp(-h(t,y,v)/tau) gamma_(x,c)(y,v)dy dv`.

Write E for expectation under the corresponding normalized Gibbs
receiver law, and Y=E y, V=E v. Its exact derivatives are

`q=U_x=(x-Y)/delta=E h_y`,
`p=U_c=2b(c-V)=E h_v`, and `U_t=E h_t`.

Integration by parts in y, with v retained, gives

`E[v h_y]=E[v(x-y)/delta]
          =V q-Cov(y,v)/delta`.

Consequently, on the ACTUAL Gibbs receiver law,

`U_t+V U_x=E[(partial_t+v partial_y)h]+Cov(y,v)/delta
          =E[Th]-tau U_xc/(2b)
          =E[Th]+tau V_x`.                             (GPM1)

The covariance sign follows also directly from
`U_xc=-2b Cov(y,v)/(delta tau)`. The extra term is not discarded.
It belongs to this diagonal metric; GPM1 is not an impossibility
statement for other compatible metrics.

The Gibbs variational identity is

`U_tau=E h+tau KL(Gibbs||gamma_(x,c))>=0`.

The Gaussian relative-entropy bound on the receiver mean gives

`delta q^2/2+p^2/(4b)<=tau KL(Gibbs||gamma)<=U_tau`.

The Hessian identity also gives the same matrix semiconcavity
`Hess U_tau<=diag(1/delta,2b)`. These facts do not make (Y,V) a
true minimizer of h. In particular a bimodal Gibbs law can have its
mean Y inside the noncontact interval described by GPU11. Neither
the averaged source E[Th] nor the height U_tau bounds the value or
receiving curvature of h at that mean point.

## 2. A time-compatible metric cancels the correction exactly

Fix an arbitrary focus time T_* and write s=t-T_*. Replace the
quadratic by

`Q_t(x,c;y,v)=[x-y-s(c-v)]^2/(2delta)+b(c-v)^2`.        (GPM2)

The Gaussian normalizer is independent of t: the shear has unit
Jacobian. The exact metric identity is

`(partial_t+c partial_x+v partial_y)Q_t=0`.

For the normalized Gibbs envelope with this reference, integration
by parts in y therefore gives

`U_t+c U_x=E[Th]`.                                     (GPM3)

For a genuine smooth stationary minimizing branch, the same calculation
without averaging gives `U_t+c U_x=Th(t,Y,V)`. No covariance correction
remains. This is the precise cancellation requested by the compatible
quadratic, not a change in the original kinetic field or source row.

In the free coordinates

`S=x-s c`, `R=y-s v`, `h_tilde(t,R,v)=h(t,R+s v,v)`,

the quadratic is simply `(S-R)^2/(2delta)+b(c-v)^2`, and
`partial_t h_tilde=Th`. The natural monotone spatial receiver of
the smooth proximal map is R. At a fixed physical time,

`R=S-delta U_tilde,S`,
`V=c-U_tilde,c/(2b)`, and `Y=R+s V`.                    (GPM4)

Thus `R_S>=0` follows from semiconcavity. A common R current at
s nonzero need not be a common actual Y current: the true velocities
of the two colors may differ. Nor does a completed R image consist
automatically of true minimizers.

## 3. A focused terminal slice and the exact remaining trace

At t=T_* one has s=0, hence R=Y. Thus a SINGLE terminally focused
metric gives both the exact free-center material identity GPM3 on
the preceding interval and actual-Y geometry at the terminal slice.
For the free Brownian center, conditioning on terminal C_T=c gives
`partial_z X_T=T/2`; consequently the smooth terminal true-Y response
has the nonnegative factor `(T/2)Y_x` at this focused slice.

This observation does not yet supply the receiving-work estimate
needed by the native comparison. A source bound integrated over
`t<T_*` for the envelope with fixed T_* does not bound its receiving
curvature at `t=T_*`. If T_* varies, both the minimizing map and the
charged source law vary with it. Taking a diagonal trace requires
a separate estimate. One cannot infer it by Fubini from the two-time
interior integral.

If instead one sets T_*=t at every current physical time, the metric
is again the fixed diagonal one. Differentiating this moving focus
adds its genuine parameter derivative. If the center drift remains
c, the Gibbs identity becomes

`U_t+c U_x=E[Th]+(c-V)U_x+Cov(y,v)/delta`.

Changing the actual center drift to the barycentric V removes the
displayed `(c-V)U_x` term and gives GPM1. For a true minimizing
branch the covariance term is absent, but the free-center correction
`(c-V)U_x` remains. Thus neither a cancellation nor a drift change
is obtained by silently moving the focus during the same law.

For true smooth minimizers, the full velocity penalty has curvature
`2b+s^2/delta`, so the usual negative-curvature bound remains available
at each such contact. A Gibbs average lacks that pointwise minimizing
comparison; its own receiving inequality must be established. The
remaining obligations are actual receiving source control and a
law-compatible passage through nonunique contacts, not the formal
material derivative identity.

Version record: v1, blob
`16d3a0c0943aa88aa282e01401e296a15a0acc85`, is preserved in
`../versions/native_gibbs_and_focused_proximal_material_identities_v1.md`.
Version 2 explicitly distinguishes the free-center and barycentric
drifts in the moving-focus sentence, following the independent audit.

# Next interface for the convex inverse-spread mixture

Written 2026-10-25 at the execution boundary by `/root/uniform_switching`.
Author-checked local algebra only. CIE's density bound is not proved.

For one fixed Gaussian velocity feature from CIE1, let
U=(m,Q), J=(j,j_Q), and F(U)=m^(q-N)Q^N. Under physical transport,
U_t+J_x=0. Hence

    partial_t F+partial_x[grad F dot J]
          =U_x^T D^2F J.

The function F is homogeneous of degree q, so
D^2F(U)U=(q-1)grad F(U). The feature center b is a constant parameter.
Replacing J with J-bU therefore changes the spatially integrated right
side by b(q-1)int partial_x F=0, whenever boundary flux removal is justified.
Thus the relevant flux may be taken relative to the feature's fixed
velocity center. There is no optimized-root derivative in this identity.

Since D^2F is positive semidefinite, for every eta>0,

    U_x^T D^2F (J-bU)
       <=(eta/2)U_x^T D^2F U_x
           +(1/(2eta))(J-bU)^T D^2F(J-bU).

The first term is the Gaussian Fisher integrand in CIE2. The exact next
obligation is to control the second term after the positive integration in
the velocity-feature center and scale, using actual-law moments and MFS
collision dissipation. No such bound, admissible global flux removal, or
zero-spatial-smoothing trace is supplied here. Those remain prerequisites
for using the convex mixture to prove a density estimate.
